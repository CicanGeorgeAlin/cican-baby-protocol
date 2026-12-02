#!/usr/bin/env python3
"""Dependency-free smoke checks for the CICAN Baby Protocol static site."""
from html.parser import HTMLParser
from pathlib import Path
import base64
import json
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
errors = []

class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
        self.title = False
        self.main = False
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "title":
            self.title = True
        if tag == "main":
            self.main = True
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        for attr in ("href", "src"):
            value = attrs.get(attr)
            if value:
                self.links.append(value)

required_pages = [
    "index.html", "copyright.html", "privacy.html", "terms.html",
    "safeguarding.html", "disclaimer.html", "evidence-standard.html",
    "legal-register.html", "activity-guide.html", "activity-register.html", "learning-pathway.html", "evidence-explorer.html", "activity-review.html", "change-log.html", "project-status.html", "research-library.html", "protocol-spec.html", "404.html",
]
for name in required_pages:
    path = ROOT / name
    if not path.is_file():
        errors.append(f"Missing required page: {name}")
        continue
    parser = PageParser()
    parser.feed(path.read_text(encoding="utf-8"))
    if not parser.title:
        errors.append(f"{name}: missing title element")
    if name != "404.html" and not parser.main:
        errors.append(f"{name}: missing main element")
    for link in parser.links:
        if link.startswith(("https://", "http://", "mailto:", "tel:", "#", "data:")):
            if link.startswith("#") and link != "#" and name == "index.html" and link[1:] not in parser.ids:
                errors.append(f"{name}: missing anchor {link}")
            continue
        target = link.split("#", 1)[0].split("?", 1)[0]
        if not target:
            continue
        if not (ROOT / target).exists():
            errors.append(f"{name}: broken local link {link}")

photo = ROOT / "assets" / "founder-photo.b64"
if not photo.is_file():
    errors.append("Missing founder photo asset")
else:
    try:
        raw = base64.b64decode(photo.read_text(encoding="ascii").strip(), validate=True)
        if not raw.startswith(bytes.fromhex("ffd8ff")):
            errors.append("Founder photo asset is not JPEG data")
    except Exception as exc:
        errors.append(f"Founder photo base64 is invalid: {exc}")

for asset in ("favicon.svg", "robots.txt", "sitemap.xml", ".nojekyll", "schemas/activity-register.schema.json", "schemas/source-register.schema.json", "data/source-register.json", "schemas/activity-review-register.schema.json", "data/activity-review-register.json", "schemas/project-change-log.schema.json", "data/project-change-log.json"):
    if not (ROOT / asset).exists():
        errors.append(f"Missing site asset: {asset}")

try:
    sitemap = ET.parse(ROOT / "sitemap.xml").getroot()
    locs = [e.text or "" for e in sitemap.iter() if e.tag.endswith("loc")]
    if not any(url.endswith("/cican-baby-protocol/") for url in locs):
        errors.append("Sitemap is missing the home page")
    if not any(url.endswith("/legal-register.html") for url in locs):
        errors.append("Sitemap is missing the legal register")
    if not any(url.endswith("/activity-guide.html") for url in locs):
        errors.append("Sitemap is missing the activity guide")
    if not any(url.endswith("/activity-register.html") for url in locs):
        errors.append("Sitemap is missing the activity register")
    if not any(url.endswith("/project-status.html") for url in locs):
        errors.append("Sitemap is missing the project status page")
    if not any(url.endswith("/research-library.html") for url in locs):
        errors.append("Sitemap is missing the research library")
    if not any(url.endswith("/protocol-spec.html") for url in locs):
        errors.append("Sitemap is missing the protocol specification")
except Exception as exc:
    errors.append(f"Sitemap XML invalid: {exc}")

research = (ROOT / "RESEARCH-LIBRARY.md").read_text(encoding="utf-8")
for record in ("R-001", "R-002", "R-003", "R-004", "R-005", "R-006", "R-007", "R-008", "R-009", "R-010", "R-011", "R-012", "R-013", "R-014", "R-015", "R-016", "R-017", "R-018"):
    if record not in research:
        errors.append(f"Research library missing source record {record}")
try:
    activity_data = json.loads((ROOT / "data" / "activity-register.json").read_text(encoding="utf-8"))
    records = activity_data.get("records", [])
    ids = [record.get("id") for record in records]
    if len(ids) != len(set(ids)):
        errors.append("Activity register contains duplicate IDs")
    if len(records) != 16:
        errors.append(f"Expected 16 activity records, found {len(records)}")
    if len(records) < 1:
        errors.append("Activity register contains no records")
    required_fields = ("id", "title", "age_navigation", "classification", "purpose", "materials", "steps", "adult_supervision", "hazards", "controls", "adaptations", "stop_conditions", "evidence_refs", "review_status")
    research_ids = set(re.findall(r"R-\d{3}", research))
    for record in records:
        for field in required_fields:
            if not record.get(field):
                errors.append(f"Activity {record.get('id', 'unknown')} missing field {field}")
        for field in ("materials", "steps", "hazards", "controls", "adaptations", "stop_conditions", "evidence_refs"):
            if not isinstance(record.get(field), list):
                errors.append(f"Activity {record.get('id', 'unknown')} field {field} must be an array")
        for source_id in record.get("evidence_refs", []):
            if source_id not in research_ids:
                errors.append(f"Activity {record.get('id', 'unknown')} references unknown source {source_id}")
    schema_path = ROOT / "schemas" / "activity-register.schema.json"
    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
            errors.append("Activity schema must declare JSON Schema 2020-12")
    except Exception as exc:
        errors.append(f"Activity JSON Schema invalid: {exc}")
except Exception as exc:
    errors.append(f"Activity register JSON invalid: {exc}")

try:
    source_data = json.loads((ROOT / "data" / "source-register.json").read_text(encoding="utf-8"))
    source_records = source_data.get("records", [])
    source_ids = [record.get("id") for record in source_records]
    if len(source_ids) != len(set(source_ids)):
        errors.append("Source register contains duplicate IDs")
    if len(source_records) != 18 or source_data.get("source_count") != 18:
        errors.append(f"Expected 18 research sources, found {len(source_records)}")
    source_fields = ("id", "title", "organisation", "source_type", "jurisdiction", "sources", "directly_supports", "cican_use", "limitations", "evidence_label", "activity_refs")
    for record in source_records:
        for field in source_fields:
            if field not in record or (field != "activity_refs" and not record.get(field)):
                errors.append(f"Source {record.get('id', 'unknown')} missing field {field}")
        if record.get("jurisdiction") not in ("Ireland", "International"):
            errors.append(f"Source {record.get('id', 'unknown')} has invalid jurisdiction")
        if not record.get("sources") or any(not url.startswith("https://") for url in record.get("sources", [])):
            errors.append(f"Source {record.get('id', 'unknown')} has invalid source URLs")
    activity_ids = {record.get("id") for record in records}
    for record in source_records:
        for activity_id in record.get("activity_refs", []):
            if activity_id not in activity_ids:
                errors.append(f"Source {record.get('id', 'unknown')} references unknown activity {activity_id}")
    source_schema = json.loads((ROOT / "schemas" / "source-register.schema.json").read_text(encoding="utf-8"))
    if source_schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
        errors.append("Source schema must declare JSON Schema 2020-12")
    for record in records:
        for source_id in record.get("evidence_refs", []):
            if source_id not in set(source_ids):
                errors.append(f"Activity {record.get('id', 'unknown')} references missing source record {source_id}")
except Exception as exc:
    errors.append(f"Source register validation failed: {exc}")

review_data = json.loads((ROOT / "data" / "activity-review-register.json").read_text(encoding="utf-8"))
review_schema = json.loads((ROOT / "schemas" / "activity-review-register.schema.json").read_text(encoding="utf-8"))
review_records = review_data.get("records", [])
review_ids = [record.get("activity_id") for record in review_records]
if len(review_records) != len(records) or set(review_ids) != {record.get("id") for record in records}:
    errors.append("Activity review register must cover every activity exactly once")
if len(review_data.get("criteria", [])) != 10:
    errors.append("Activity review register must contain 10 review criteria")
for review in review_records:
    if review.get("review_status") != "not_reviewed" and not review.get("reviewer"):
        errors.append(f"{review.get('activity_id')} has a review status without a named reviewer")
    if review.get("review_status") == "reviewed_with_limitations" and not review.get("review_date"):
        errors.append(f"{review.get('activity_id')} is marked reviewed without a review date")
if review_schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
    errors.append("Activity review schema must declare JSON Schema 2020-12")

change_log = json.loads((ROOT / "data" / "project-change-log.json").read_text(encoding="utf-8"))
change_schema = json.loads((ROOT / "schemas" / "project-change-log.schema.json").read_text(encoding="utf-8"))
event_ids = [event.get("event_id") for event in change_log.get("events", [])]
if len(event_ids) != len(set(event_ids)):
    errors.append("Change log contains duplicate event IDs")
if change_log.get("project") != "CICAN Baby Protocol":
    errors.append("Change log project identity is invalid")
for event in change_log.get("events", []):
    if not event.get("event_id") or not event.get("date") or not event.get("version") or not event.get("summary"):
        errors.append("Change log event is missing required traceability fields")
    for source_id in event.get("evidence", []):
        if source_id not in set(source_ids):
            errors.append(f"Change log event {event.get('event_id')} references unknown source {source_id}")
if change_schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
    errors.append("Change log schema must declare JSON Schema 2020-12")

spec = (ROOT / "PROTOCOL-SPEC.md").read_text(encoding="utf-8")
for domain in ("Good health", "Adequate nutrition", "Safety and security", "Responsive caregiving", "Opportunities for early learning"):
    if domain not in spec:
        errors.append(f"Protocol specification missing domain: {domain}")

index = (ROOT / "index.html").read_text(encoding="utf-8")
for marker in ('id="beginning"', 'id="activities"', 'id="stages"', 'id="safety"', 'id="sources"', 'id="legal"', 'Skip to content', '© 2026 CICAN GEORGE ALIN'):
    if marker not in index:
        errors.append(f"Home page missing required marker: {marker}")

activity_page = (ROOT / "activity-register.html").read_text(encoding="utf-8")
for marker in ('id="search"', 'id="age"', 'id="count"', 'data-search=', 'research-library.html#R-013'):
    if marker not in activity_page:
        errors.append(f"Activity register missing interactive/filter marker: {marker}")

pathway_page = (ROOT / "learning-pathway.html").read_text(encoding="utf-8")
for marker in ('id="search"', 'id="age"', 'id="topic"', 'id="count"', 'not a test', 'data-topics='):
    if marker not in pathway_page:
        errors.append(f"Learning pathway missing required marker: {marker}")
if not (ROOT / "schemas" / "activity-register.schema.json").is_file():
    errors.append("Missing activity register JSON Schema")

evidence_page = (ROOT / "evidence-explorer.html").read_text(encoding="utf-8")
for marker in ('id="search"', 'id="jurisdiction"', 'id="type"', 'data/source-register.json', 'CICAN use: ', 'Limitations: ', 'Activities referencing this source', 'activity-register.html#'):
    if marker not in evidence_page:
        errors.append(f"Evidence Explorer missing required marker: {marker}")

review_page = (ROOT / "activity-review.html").read_text(encoding="utf-8")
for marker in ('id="search"', 'id="status"', 'data/activity-review-register.json', 'Publication gate:', 'All 16 activities remain drafts'):
    if marker not in review_page:
        errors.append(f"Activity Review page missing required marker: {marker}")

change_page = (ROOT / "change-log.html").read_text(encoding="utf-8")
for marker in ('id="search"', 'id="type"', 'data/project-change-log.json', 'Never publish:', 'not a tamper-proof'):
    if marker not in change_page:
        errors.append(f"Change Log page missing required marker: {marker}")

if errors:
    print("CICAN site checks FAILED:")
    for error in errors:
        print(" -", error)
    sys.exit(1)
print(f"CICAN site checks passed: {len(required_pages)} pages and site assets verified.")
