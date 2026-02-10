import csv
from analyzer import (
    filter_high_engagement,
    map_engagement,
    average_engagement
)

# Load data from CSV
def load_data(filename):
    with open(filename, 'r') as file:
        reader = csv.DictReader(file)
        return list(map(lambda row: {
            'post_id': int(row['post_id']),
            'likes': int(row['likes']),
            'comments': int(row['comments']),
            'shares': int(row['shares']),
            'category': row['category']
        }, reader))

def main():
    posts = load_data('social_media_data.csv')

    print("\n--- SOCIAL MEDIA DATA ANALYSIS ---")

    enriched_posts = map_engagement(posts)
    high_engagement = filter_high_engagement(posts)

    print("\nHigh Engagement Posts:")
    for post in high_engagement:
        print(post)

    avg = average_engagement(posts)
    print(f"\nAverage Engagement Score: {avg:.2f}")