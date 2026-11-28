# Nichole Smith’s public website

The site is a collection of standalone HTML pages. GitHub Pages serves the repository through its existing deployment workflow on `main`.

## Information architecture

| Route | Reader’s task | What belongs here |
| --- | --- | --- |
| `/` | Get oriented and find a starting point | Short introduction, a few representative artifacts, and links to research, writing, and services |
| `/projects.html` · Selected Work | Assess career-relevant capabilities | Work samples with a role or contribution, a date or stage, and a link to a public artifact or CV record |
| `/research.html` · Research | Understand the questions and methods | Research programs, questions connecting projects, and links into the corresponding archive sections |
| `/archive.html` · Research Archive | Find a specific project or artifact | Public summaries, publications, historical material, experiments, and works in progress organized by subject |
| `/writing.html` · Writing | Find essays and commentary | Public essays and links to their publishing venue |
| `/cv.html` · CV | Verify experience and publications | Education, appointments, teaching, leadership, publication citations, and links to related work samples |
| `/contact.html` · Contact | Start an inquiry | Contact routes for work, collaboration, and services |

Give an artifact one canonical home. The homepage, selected work, archive, and CV can point to the same artifact from different contexts. Keep existing URLs and section anchors stable when updating copy.

## Publication pipeline

1. **Select from the Master Project List.** Read the current project record and locate the underlying artifact. Capture the title, scope, contribution, date, stage, and public destination for the entry. Keep the working inventory in its existing private location.
2. **Prepare the public record.** Verify dates, roles, authorship, and factual claims against the artifact or another appropriate source. Check that the text, attachments, metadata, and linked material are suitable for public release. Use a short public project summary where the underlying material is still being prepared or is private.
3. **Choose the route.** Add a subject entry to the archive when the project helps readers understand the portfolio. Update Research when a program’s questions or scope change. Promote items to Selected Work when the contribution and a public artifact or CV record together substantiate a capability. Update the CV for formal accomplishments and the homepage for a representative few items.
4. **Preview and verify.** Run `python3 -m http.server 8000` from the repository root. Open the changed routes locally and check navigation, section anchors, source links, downloads, and a narrow viewport. Read each entry as a visitor would. Verify that its stage matches the evidence, such as proposal, prototype, pilot, publication, or historical record.
5. **Publish and confirm.** Land the reviewed change on `main` and check the GitHub Pages deployment. Open the changed URLs on the live site and confirm the expected text and artifacts are visible. Record the canonical public URL with the project in the private inventory when available so future edits can update the existing entry.

Research stage and public availability can change independently. An archived project can have a published artifact, and a current project can have only a public summary. Update the existing entry when its evidence, stage, or destination changes. Use dated labels for event-specific resources.
