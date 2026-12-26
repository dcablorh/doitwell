# Maintain the catalog

1. Check the existing entry names and URLs before adding a resource.
2. Use the next sequential three-digit ID for genuinely new resources; extend an existing entry for alternate links.
3. Record the name, official link, category, description, usage and verification status. Add license, framework, cost and requirements when relevant and confirmed.
4. Keep actual skills distinct from galleries, asset collections, component libraries and tools.
5. Label incomplete or inaccessible links, historical/inactive resources and unverified claims honestly. Do not guess missing links.
6. Check official resources where possible. Do not install, purchase, or execute tools merely to bookmark them.
7. Update the current directory total and run `python3 scripts/check_catalog.py`. Review the diff before saving.
8. Run `python3 scripts/check_catalog.py --sync` after changing the root catalog and commit the generated `skills/doitwell/references/MASTER_SKILLS.md` snapshot alongside it. Never edit that generated file separately. This one mirror is required for self-contained skills CLI installation; do not create additional catalog copies. Run the checker without flags before committing.

Prefer original summaries. Respect third-party licenses, privacy, and attribution.
