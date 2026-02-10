import csv
from functools import reduce

def load_data(file_path):
    with open(file_path, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        return list(map(lambda row: {
            "post_id": int(row["post_id"]),
            "user": row["user"],
            "likes": int(row["likes"]),
            "comments": int(row["comments"]),
            "shares": int(row["shares"])
        }, reader))


def calculate_engagement(post):
    return post["likes"] + post["comments"] + post["shares"]


def add_engagement_score(data):
    return list(map(
        lambda post: {**post, "engagement": calculate_engagement(post)},
        data
    ))


def filter_high_engagement(data, threshold=100):
    return list(filter(
        lambda post: post["engagement"] >= threshold,
        data
    ))


def average_engagement(data):
    total = reduce(lambda acc, post: acc + post["engagement"], data, 0)
    return total / len(data) if data else 0


def main():
    data = load_data("data/social_media_data.csv")
    enriched_data = add_engagement_score(data)
    high_posts = filter_high_engagement(enriched_data)
    avg_eng = average_engagement(enriched_data)

    print("\n--- Social Media Data Analyzer ---\n")

    print("High Performing Posts:")
    for post in high_posts:
        print(post)

    print(f"\nAverage Engagement Score: {avg_eng:.2f}")


if __name__ == "__main__":
    main()

