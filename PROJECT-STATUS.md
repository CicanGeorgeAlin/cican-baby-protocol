# Project status and completion gates

**Project:** CICAN Baby Protocol  
**Founder:** CICAN GEORGE ALIN  
**Status date:** 2 December 2026  
**Current phase:** Public educational research website

## Completed in the current build

- Responsive dark website with founder childhood photograph and origin story.
- Development-stage overview and three learning tracks.
- Child welfare and activity safety boundaries.
- Source-linked activity guide with HSE and WHO references.
- Copyright and permissions policy.
- Privacy notice with explicit disclosure of the current contact-channel gap.
- Website terms and educational disclaimer.
- Safeguarding framework that does not falsely claim to be a statutory Child Safeguarding Statement.
- Irish/EU legal register and evidence editorial standard.
- Favicon, canonical metadata, sitemap, robots.txt and custom 404 page.
- Automated static checks for required pages, internal links, photo asset integrity, homepage sections and sitemap.
- GitHub Actions quality workflow and GitHub Pages deployment workflow.

## Verified technical checks

The automated GitHub Actions workflow checks all required HTML pages, local links, the founder photo asset, key homepage sections, sitemap entries, ten research-source records and all five protocol domains. It does not replace manual review on mobile devices or independent browser testing.

- [GitHub Actions — latest workflow runs](https://github.com/CicanGeorgeAlin/cican-baby-protocol/actions)
- The current required-page suite contains 13 HTML pages.

- [GitHub Actions — latest workflow runs](https://github.com/CicanGeorgeAlin/cican-baby-protocol/actions)
- [Research library](research-library.html)
- [Protocol specification 0.1](protocol-spec.html)

## Outstanding owner/legal review gates

These items cannot be honestly completed by code alone:

1. **Photograph rights:** retain written permission/licence from the photographer or copyright holder. The founder being depicted does not alone establish copyright ownership.
2. **Private privacy contact:** establish a private contact route and document the controller's contact details and processing purposes, lawful bases, recipients and retention periods. Do not use public GitHub issues for personal or sensitive requests.
3. **Irish legal review:** have an Irish solicitor review the terms, privacy notice, copyright wording and the precise scope of any proposed future service.
4. **Child-development review:** obtain qualified review of all developmental claims, age bands and proposed activities before calling this a validated protocol or programme.
5. **Safeguarding applicability:** before any service is provided to children, assess the actual activity and structure against the revised Children First Act 2015, Tusla guidance, relevant-service definitions, mandated-person duties and vetting requirements. Prepare statutory documents where required.
6. **Physical activities:** before classes or workshops, obtain activity-specific risk assessments, suitable instructors, safeguarding procedures, insurance, venue safety and first-aid arrangements.
7. **Future data features:** do not add forms, accounts, analytics, mailing lists, child profiles, health data or uploads until the privacy and security design is reviewed.

## Release rule

The current site may be described as an independent educational research website. It must not be described as a clinically validated programme, childcare service, school, therapy, professional qualification or certified safeguarding provider.

No child-facing service, enrolment, payment or collection of children's personal data may be launched until the relevant legal, professional, safeguarding, insurance and operational gates have been completed.

## Next development priorities

1. Expand the source register with Irish Aistear and primary-school curriculum sources, Sport Ireland safeguarding guidance and age-relevant research for older children.
2. Build activity records with unique IDs, hazards, adaptations, child choice and exact source links.
3. Keep the 0.1 specification under change control and do not call it validated.
4. Arrange external professional review before publishing any claim of validation or programme effectiveness.


## Latest catalogue update — 2 December 2026

- Activity register expanded to 16 draft records and includes client-side text search and age-range filtering.
- Added Irish source records R-011 to R-013 covering HSE play guidance, non-food choking risks and Coimisiún na Meán parent guidance.
- Quality checks now require all 13 research records, exactly 16 activity records, required record fields and activity-register filter controls.
- All activities remain draft examples; citations do not constitute endorsement or validation.


## Research and validation update — 2 December 2026

- Research library now contains 18 source records, including Irish inclusion guidance (AIM), Children First safeguarding guidance (Tusla / Government), and NCCA / Department of Education STEM framework and policy sources.
- Activity records link to source IDs where the source provides relevant context; these links do not imply endorsement or activity validation.
- Added `schemas/activity-register.schema.json` (JSON Schema 2020-12) and expanded automated checks for schema validity, unique activity IDs, required fields, array types and known evidence references.
- The 16 activity records remain illustrative CICAN proposals or adaptations. No clinical, developmental or educational outcome is guaranteed.


## Learning pathway update — 2 December 2026

- Added topic tags to all 16 activity records and updated the JSON Schema to require them.
- Published `learning-pathway.html` with search, age-navigation and topic filters.
- Explicitly labels the pathway as optional browsing, not a developmental sequence, milestone chart, assessment or validated curriculum.
- Added activity record anchors, homepage navigation, sitemap entry and automated smoke checks.


## Evidence Explorer update — 2 December 2026

- Converted all 18 documented research records into `data/source-register.json`, preserving each record's organisation, source type, jurisdiction label, source URLs, direct support, CICAN use, limitations and evidence label.
- Added `schemas/source-register.schema.json` and a searchable Evidence Explorer with jurisdiction and source-type filters.
- Added homepage navigation, sitemap entry and automated checks for source count, duplicate IDs, required fields, HTTPS links and activity-to-source references.
- The explorer distinguishes what a source directly supports from how CICAN proposes to use it; inclusion in the register does not imply endorsement.

- Evidence Explorer now shows the activity records that cite each source; sources not currently used by activities are explicitly identified.


## Activity Review System — 2 December 2026

- Added a structured review register for all 16 draft activities, with 10 review criteria covering safeguarding, hazards, age-context, accessibility, evidence, copyright, stop conditions, external review, legal scope and publication control.
- Added a searchable review dashboard, JSON Schema, homepage and sitemap links, and automated checks that every activity is represented exactly once.
- All activities remain `not_reviewed`. No automated check assigns reviewer approval. A reviewed-with-limitations designation requires a named reviewer and review date; this does not imply clinical validation or official endorsement.


## Change Log and Incident Governance — 2 December 2026

- Added six dated project change events covering research expansion, activity register, pathway, Evidence Explorer, source-data correction and Activity Review System.
- Added a searchable public change-log page, structured JSON event register and JSON Schema.
- Added a privacy-safe incident template. Public entries explicitly exclude identifying child/family data and are not a safeguarding reporting channel or tamper-proof statutory audit system.
- Added homepage and sitemap navigation and automated checks for unique event IDs, required traceability fields and source references.
