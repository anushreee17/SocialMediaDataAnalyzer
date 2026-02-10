from functools import reduce

# Pure function to calculate engagement score
def engagement_score(post):
    return post['likes'] + 2 * post['comments'] + 3 * post['shares']

# Filter high engagement posts
def filter_high_engagement(posts, threshold=300):
    return list(filter(lambda p: engagement_score(p) >= threshold, posts))

# Map posts to engagement scores
def map_engagement(posts):
    return list(map(lambda p: {**p, 'score': engagement_score(p)}, posts))

# Reduce to calculate total engagement
def total_engagement(posts):
    return reduce(lambda acc, p: acc + engagement_score(p), posts, 0)

# Average engagement
def average_engagement(posts):
    return total_engagement(posts) / len(posts)
