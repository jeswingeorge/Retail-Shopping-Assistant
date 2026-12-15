# Learning log

For each stage:
- What I thought at first:
- What I learned:
- My interview answer:

## Stage 1 and 2: text preparation concepts

### What I thought at first
I did not know these concepts, so I could not say whether our data needs chunking.

### What I learned

**Embedding**
A model turns a piece of text into a list of numbers. Texts with similar meaning get similar numbers, so "cricket bat" ends up near "willow bat". We use this in stage 4.

**Token limit**
An embedding model reads only a limited amount of text. A token is roughly a word piece, about 4 characters. `all-MiniLM-L6-v2` reads about 256 tokens (roughly 1,000 characters). The rest is cut off silently, with no error.

**Chunking**
Split a long text into smaller pieces. Each chunk gets its own embedding. All chunks keep the same product ID, so a hit on any chunk returns the whole product.

**Trade-off**
- Too long, no chunking: the end is cut off, or the embedding blurs many topics together.
- Too short, many chunks: a chunk loses context. "Material: HDPE nylon, 10 x 10 ft" no longer says it is a cricket net.

**In our data (11,374 products after the drops)**
- 786 of 4,798 descriptions (16%) are longer than about 1,000 characters.
- 1,333 products (12%) have combined title, highlights and description longer than that.
- Titles and highlights are short. The longest description is 4,866 characters.

**Decision on chunking:** still open.

### My interview answer
(not yet)
