"""Budget kill switch: when the project's spend reaches its budget, stop public traffic to
the graders by making their ingress internal-only. Nothing is deleted; to turn one back on:

  gcloud run services update vhdlbits-grader --region us-central1 --ingress all
  gcloud run services update aniky-grader --region us-central1 --ingress all

GRADER_SERVICE is a comma-separated list of projects/<p>/locations/<r>/services/<s>.

Triggered by the budget's Pub/Sub notifications (grader/deploy.sh killswitch).
"""
import base64
import json
import os

import functions_framework
import google.auth
from google.auth.transport.requests import AuthorizedSession

SERVICES = [x.strip() for x in os.environ["GRADER_SERVICE"].split(",") if x.strip()]


@functions_framework.cloud_event
def on_budget(event):
    msg = json.loads(base64.b64decode(event.data["message"]["data"]))
    cost, budget = msg.get("costAmount", 0), msg.get("budgetAmount", 0)
    print(json.dumps({"cost": cost, "budget": budget}))
    if budget <= 0 or cost < budget:
        return
    creds, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
    session, failed = AuthorizedSession(creds), []
    for service in SERVICES:
        r = session.patch(f"https://run.googleapis.com/v2/{service}?update_mask=ingress",
                          json={"ingress": "INGRESS_TRAFFIC_INTERNAL_ONLY"})
        print(f"budget reached: {service} ingress set to internal only ({r.status_code} {r.text[:300]})")
        if not r.ok:
            failed.append(service)
    if failed:
        raise RuntimeError(f"could not lock {', '.join(failed)}")
