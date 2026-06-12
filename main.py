# Programlama Lab II - Proje 3
# TXT dosyasindaki kelime sayilarini HEAP yapisi ile siralayan program
# Not: Hoca isterse txt dosya yolu girilebilir. Enter'a basilirsa asagidaki ornek metin kullanilir.

import re

TURKISH_ALPHABET = "abcçdefgğhıijklmnoöprsştuüvyz"
ORDER = {ch: i for i, ch in enumerate(TURKISH_ALPHABET)}

SAMPLE_TEXT = "Kocaeli, Konya, Van, Ankara, Konya, Sivas, Adana, Adana"


def tr_lower(text):
    return text.replace("I", "ı").replace("İ", "i").lower()


def first_letter_order(word):
    if not word:
        return 999
    return ORDER.get(word[0], ord(word[0]) + 100)


class HeapNode:
    def __init__(self, word, count=1):
        self.word = word
        self.count = count

    def __str__(self):
        return f"{self.word.capitalize()} ({self.count})"


class WordHeap:
    def __init__(self):
        self.heap = []
        self.index_map = {}

    def higher_priority(self, a, b):
        # 1) Kelimenin ilk harfine gore A'dan Z'ye siralama
        if first_letter_order(a.word) != first_letter_order(b.word):
            return first_letter_order(a.word) < first_letter_order(b.word)

        # 2) Ilk harf ayniysa, dosyada daha fazla gecen kelime once gelir
        if a.count != b.count:
            return a.count > b.count

        # 3) Sayilar da esitse alfabetik siralama yapilir
        return a.word < b.word

    def swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
        self.index_map[self.heap[i].word] = i
        self.index_map[self.heap[j].word] = j

    def parent(self, i):
        return (i - 1) // 2

    def left_child(self, i):
        return 2 * i + 1

    def right_child(self, i):
        return 2 * i + 2

    def heapify_up(self, i):
        while i > 0:
            p = self.parent(i)
            if self.higher_priority(self.heap[i], self.heap[p]):
                self.swap(i, p)
                i = p
            else:
                break

    def heapify_down(self, i):
        size = len(self.heap)
        while True:
            left = self.left_child(i)
            right = self.right_child(i)
            best = i

            if left < size and self.higher_priority(self.heap[left], self.heap[best]):
                best = left
            if right < size and self.higher_priority(self.heap[right], self.heap[best]):
                best = right

            if best != i:
                self.swap(i, best)
                i = best
            else:
                break

    def insert_or_update(self, word):
        if word in self.index_map:
            idx = self.index_map[word]
            self.heap[idx].count += 1
            self.heapify_up(idx)
            self.heapify_down(self.index_map[word])
        else:
            self.heap.append(HeapNode(word, 1))
            idx = len(self.heap) - 1
            self.index_map[word] = idx
            self.heapify_up(idx)

    def pop(self):
        if not self.heap:
            return None

        root = self.heap[0]
        last = self.heap.pop()
        del self.index_map[root.word]

        if self.heap:
            self.heap[0] = last
            self.index_map[last.word] = 0
            self.heapify_down(0)

        return root

    def to_sorted_list(self):
        copy_heap = WordHeap()
        for node in self.heap:
            copy_heap.heap.append(HeapNode(node.word, node.count))
        copy_heap.index_map = {node.word: i for i, node in enumerate(copy_heap.heap)}

        result = []
        while copy_heap.heap:
            result.append(copy_heap.pop())
        return result

    def print_heap_levels(self):
        if not self.heap:
            print("Heap bos")
            return

        level = 0
        index = 0
        while index < len(self.heap):
            count = 2 ** level
            nodes = self.heap[index:index + count]
            print("Level", level, ":", " | ".join(str(node) for node in nodes))
            index += count
            level += 1


def words_from_text(text):
    text = tr_lower(text)
    return re.findall(r"[a-zçğıöşü]+", text)


def read_words():
    file_path = ""

    if file_path == "":
        text = SAMPLE_TEXT
        return words_from_text(text)

    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()
    return words_from_text(text)


def main():
    words = read_words()
    word_heap = WordHeap()

    print("\nDosyadan/Metinden okunan kelimeler:")
    print(", ".join(word.capitalize() for word in words))

    print("\nHeap adimlari:")
    for i, word in enumerate(words, start=1):
        print(f"\n{i}. kelime eklendi/guncellendi: {word.capitalize()}")
        word_heap.insert_or_update(word)
        word_heap.print_heap_levels()

    print("\nSonuc - Kelimeler ve gecme sayilari:")
    for node in word_heap.to_sorted_list():
        print(f"{node.word.capitalize()}: {node.count}")


if __name__ == "__main__":
    main()
