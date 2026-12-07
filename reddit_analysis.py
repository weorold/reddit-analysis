import re
import csv
from collections import Counter
import nltk
STOP_WORDS = set(nltk.corpus.stopwords.words("english"))

def clean_text(text):
    """Return cleaned text: remove URLs and normalize whitespace."""

    # TODO: remove URLs
    text = re.sub(r"http\S+|www\.\S+", "", text)

    # TODO: normalize whitespace and trim
    text = re.sub(r"\s+", " ", text)
    return text.strip()


class RedditPost:
    """Represent one Reddit post."""

    def __init__(self, text, source):
        # TODO: initialize attributes
        self.text = text
        self.source = source
        self.cleaned = False

    def clean_text(self):
        # TODO: clean self.text and update self.cleaned
        self.text = clean_text(self.text)
        self.cleaned = True

    def word_count(self):
        # TODO: return word count
        return len(self.text.split())

    def character_count(self):
        # TODO: return character count
        return len(self.text)

    def display(self):
        # TODO: print a summary without exposing full post text
        print(self.source, self.word_count(), "words", self.character_count(), "characters")


class RedditDataset:
    """Store and manage RedditPost objects from one source."""

    def __init__(self, source):
        # TODO: initialize source and posts
        self.source = source
        self.posts = []

    def load_from_file(self, filename):
        # TODO: read one post per non-empty line and create objects
        with open(filename, encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    post = RedditPost(line, self.source)
                    self.posts.append(post)

    def clean_posts(self):
        # TODO: clean, remove empty posts and deduplicate
        examined_posts = set()
        cleaned_posts = []

        for post in self.posts:
            post.clean_text()
            comparison = post.text.lower()
            if post.text:
                if comparison not in examined_posts:
                    examined_posts.add(comparison)
                    cleaned_posts.append(post)

        self.posts = cleaned_posts

    def post_count(self):
        # TODO: return number of posts
        return len(self.posts)

    def average_word_count(self):
        # TODO: return average word count, or 0 for an empty dataset
        if self.post_count() == 0:
            return 0
        
        total = 0
        for post in self.posts:
            total += post.word_count()
        
        return total / self.post_count()

    def average_character_count(self):
        # TODO: return average character count, or 0 for an empty dataset
        if self.post_count() == 0:
            return 0
        
        total = 0
        for post in self.posts:
            total += post.character_count()
        
        return total / self.post_count()

    def longest_post(self):
        # TODO: return the post with greatest character count, or None
        if self.post_count() == 0:
            return None
        
        current_longest = self.posts[0]
        for post in self.posts:
            if post.character_count() > current_longest.character_count():
                current_longest = post
        
        return current_longest

    def shortest_post(self):
        # TODO: return the post with smallest character count, or None
        if self.post_count() == 0:
            return None
        
        current_shortest = self.posts[0]
        for post in self.posts:
            if post.character_count() < current_shortest.character_count():
                current_shortest = post
    
        return current_shortest


class RedditAnalyzer:
    """Compare two RedditDataset objects."""

    def __init__(self, dataset_a, dataset_b):
        # TODO: initialize attributes
        self.dataset_a = dataset_a
        self.dataset_b = dataset_b

    def compare_post_counts(self):
        # TODO: return counts for both datasets
        return self.dataset_a.post_count(), self.dataset_b.post_count()

    def compare_average_word_count(self):
        # TODO: return averages for both datasets
        return self.dataset_a.average_word_count(), self.dataset_b.average_word_count()

    def compare_average_character_count(self):
        # TODO: return averages for both datasets
        return self.dataset_a.average_character_count(), self.dataset_b.average_character_count()

    def print_summary(self):
        # TODO: print a concise comparative summary
        posts_a, posts_b = self.compare_post_counts()
        words_a, words_b = self.compare_average_word_count()
        chars_a, chars_b = self.compare_average_character_count()
        print(f"Number of posts: {self.dataset_a.source}: {posts_a} | {self.dataset_b.source}: {posts_b}")
        print(f"Average word count: {self.dataset_a.source}: {words_a:.1f} | {self.dataset_b.source}: {words_b:.1f}")
        print(f"Average character count: {self.dataset_a.source}: {chars_a:.1f} | {self.dataset_b.source}: {chars_b:.1f}")


class WordFrequencyAnalyzer:
    """Compares the word frequencies in the RedditDataset objects"""

    def __init__(self, dataset_a, dataset_b):
        self.dataset_a = dataset_a
        self.dataset_b = dataset_b

    def count_words(self, dataset):
        count = Counter()

        for post in dataset.posts:
            for word in re.findall(r"[a-z]+", post.text.lower()):
                if word not in STOP_WORDS:
                    count[word] += 1
    
        return count

    def compare_top_words(self, n):
        top_a = self.count_words(self.dataset_a).most_common(n)
        top_b = self.count_words(self.dataset_b).most_common(n)
        return top_a, top_b

    def print_top_words(self, n):
        top_a, top_b = self.compare_top_words(n)

        print("Rank", self.dataset_a.source, self.dataset_b.source)
        for i in range(n):
            word_a, count_a = top_a[i]
            word_b, count_b = top_b[i]
            print(i + 1, word_a, count_a, word_b, count_b)

    def export_csv(self, filename, n):
        top_a, top_b = self.compare_top_words(n)

        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Rank", self.dataset_a.source + " word", self.dataset_a.source + " count", self.dataset_b.source + " word", self.dataset_b.source + " count"])
            for i in range(n):
                word_a, count_a = top_a[i]
                word_b, count_b = top_b[i]
                writer.writerow([i + 1, word_a, count_a, word_b, count_b])


if __name__ == "__main__":
    # TODO: load, clean, and compare both datasets.
    # Files should be in the same directory as this script.

    depression = RedditDataset("depression")
    depression.load_from_file("dp_posts.tsv")
    depression.clean_posts()

    non_depression = RedditDataset("non_depression")
    non_depression.load_from_file("nondp_posts.tsv")
    non_depression.clean_posts()

    analyzer = RedditAnalyzer(depression, non_depression)
    analyzer.print_summary()

    word_analyzer = WordFrequencyAnalyzer(depression, non_depression)
    word_analyzer.print_top_words(10)
    word_analyzer.export_csv("word_frequency_summary.csv", 25)