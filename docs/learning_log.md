# Learning log

For each stage:
- What I thought at first:
- What I learned:
- My interview answer:

## Stage 1: data quality for text

Full decisions and tables: `notebooks/1.eda.ipynb`.

### What I thought at first
(fill in, in your own words)

### What I learned
- **No product ID means duplicates need rules.** Exact copies (drop), same product
  under two category paths (drop), and same title but a different price or image
  (keep, it may be a size variant). A wrongly dropped variant vanishes from search.
  A kept repeat fills the top 5 and is counted twice in the evaluation.
- **Never impute a price.** A guessed price looks real, and it would break
  "under Rs 800". Null prices stay null. Those products are left out when a price
  limit is set.
- **Overlapping counts vs buckets.** "Description null" (6,576) includes rows where
  highlights are also null. The four buckets (both null 4,683, only description
  1,893, only highlights 345, neither 4,453) do not overlap and add up to 11,374.
- **Missing text is not random.** The rows with neither field are mostly fashion
  and accessories.

### My interview answer
**Q:** Your product dataset has no unique ID. How do you decide which rows are
duplicates, and how do you know you haven't removed real products?

**My first attempt:** match on the combination of title, categories, price, MRP,
rating and description. If they all match, it is the same product.

**Feedback:**
- Right: identity comes from a combination of fields.
- Wrong: categories should not be in the match (same product, two category paths).
  Rating describes reviews, not the product.
- Missing: the "how do you know" half (validation).
- Wording: avoid circular lines ("if unique then unique") and "presume".

**Model answer (rule → edge case → validation):**
With no ID, I define a product by the fields that describe it: title, seller,
price, MRP, image and description. I leave out category, because the same product
can be listed under two category paths, and I keep rows where price or image
differs, because they may be size or colour variants. To validate, I inspected
the borderline groups by hand and weighed the two costs: a wrongly dropped variant
disappears from search, and a kept repeat crowds the top results.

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
- 1,498 products (13%) have a `text` field (title, categories, highlights,
  description) longer than that.
- Titles and highlights are short. The longest description is 4,866 characters.

**Decision on chunking:** still open.

### My interview answer
(not yet)
