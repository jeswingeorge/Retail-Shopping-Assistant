# Progress

Current stage: 2 (Clean + one text field per product)

- [x] 1 Explore (2026-12-20)
- [ ] 2 Clean
- [ ] 3 Keyword search
- [ ] 4 Semantic search
- [ ] 5 Vector store
- [ ] 6 Evaluation
- [ ] 7 RAG
- [ ] 8 Chat
- [ ] 9 Deploy

## Stage 2 status
Done:
- `clean()`, `build_text()` and `add_text_column()` in `src/data_prep.py`
- `data/processed/products.parquet` saved: 11,374 rows, with a `text` column

Open:
- Explain `build_text` back (why highlights come before description)
- Chunking decision: 1,498 texts are over ~1,000 characters (~256 tokens)
- "Foot wear" vs "Foot Wear" in `category_2`: merge or not?
- Stage 2 interview question
