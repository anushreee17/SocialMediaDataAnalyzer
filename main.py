import csv
from analyzer import (
    add_engagement_score,
    filter_high_engagement,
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

    enriched_posts = add_engagement_score(posts)
    high_engagement = filter_high_engagement(enriched_posts)

    print("\nHigh Engagement Posts:")
    for post in high_engagement:
        print(post)

    avg = average_engagement(enriched_posts)
    print(f"\nAverage Engagement Score: {avg:.2f}")


if __name__ == "__main__":
    main()
