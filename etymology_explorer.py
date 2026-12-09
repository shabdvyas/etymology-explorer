#!/usr/bin/env python3
"""Etymology Explorer - discover where English words come from."""

import argparse

ETYMOLOGIES = {
    "philosophy": {
        "origin": "Greek", "root": "philo- (love) + sophia (wisdom)",
        "story": "From Greek 'philosophia' — literally 'love of wisdom'.",
        "related": ["philanthropy", "sophisticated", "theosophy"]},
    "alphabet": {
        "origin": "Greek", "root": "alpha + beta (first two Greek letters)",
        "story": "Named after alpha and beta, the first two letters of the Greek alphabet.",
        "related": ["alphabetical", "alphanumeric", "beta"]},
    "democracy": {
        "origin": "Greek", "root": "demos (people) + kratos (rule)",
        "story": "From 'demokratia' — rule by the people.",
        "related": ["democrat", "demographic", "autocracy"]},
    "telephone": {
        "origin": "Greek", "root": "tele- (far) + phone (sound)",
        "story": "Literally 'far sound' — a device for speaking over a distance.",
        "related": ["television", "telescope", "microphone"]},
    "kindergarten": {
        "origin": "German", "root": "Kinder (children) + Garten (garden)",
        "story": "A 'garden of children' — a place where young minds grow.",
        "related": ["kindergarteners", "garden"]},
    "robot": {
        "origin": "Czech", "root": "robota (forced labour)",
        "story": "Coined by Czech writer Karel Capek in his 1920 play R.U.R.",
        "related": ["robotics", "robotic", "automation"]},
    "tsunami": {
        "origin": "Japanese", "root": "tsu (harbour) + nami (wave)",
        "story": "A 'harbour wave' — named by Japanese fishermen who saw the waves in port.",
        "related": ["typhoon", "karaoke", "origami"]},
    "shampoo": {
        "origin": "Hindi", "root": "champo (to press / massage)",
        "story": "From Hindi 'champo', brought to English by traders from India.",
        "related": ["shampooed", "conditioner"]},
    "jungle": {
        "origin": "Hindi/Sanskrit", "root": "jangala (arid, wild land)",
        "story": "From Sanskrit 'jangala' via Hindi — a wild, tangled forest.",
        "related": ["jungle gym", "jungle fever"]},
    "bazaar": {
        "origin": "Persian", "root": "bazar (market)",
        "story": "From Persian 'bazar', a marketplace — now used for any busy market.",
        "related": ["market", "bazaar sale"]},
    "algebra": {
        "origin": "Arabic", "root": "al-jabr (reunion of broken parts)",
        "story": "From Arabic 'al-jabr', the title of a 9th-century maths book.",
        "related": ["algorithm", "algebraic", "geometry"]},
    "coffee": {
        "origin": "Arabic/Turkish", "root": "qahwa (a drink)",
        "story": "From Arabic 'qahwa', via Turkish 'kahve' — the drink travelled with its name.",
        "related": ["caffeine", "cafe", "cappuccino"]},
    "avatar": {
        "origin": "Sanskrit", "root": "avatara (descent of a god)",
        "story": "From Sanskrit 'avatara' — a god descending to earth; now your digital self.",
        "related": ["avatar icon", "reincarnation"]},
    "pyjamas": {
        "origin": "Hindi/Urdu", "root": "pay (leg) + jama (garment)",
        "story": "From 'pay-jama', loose leg garments worn in India, adopted by the British.",
        "related": ["pajamas", "nightwear"]},
    "sugar": {
        "origin": "Sanskrit/Arabic", "root": "sarkara (gravel, grit)",
        "story": "From Sanskrit 'sarkara', via Arabic 'sukkar' — sugar crystals looked like gravel.",
        "related": ["sucrose", "sugary", "glucose"]},
    "serendipity": {
        "origin": "English (coined 1754)", "root": "Serendip (old name for Sri Lanka)",
        "story": "Coined by Horace Walpole from the fairy tale 'The Three Princes of Serendip'.",
        "related": ["serendipitous", "fortune", "luck"]},
}


def explore(word):
    """Print the etymology of one word, or False if unknown."""
    entry = ETYMOLOGIES.get(word.strip().lower())
    if not entry:
        print(f"No etymology found for '{word}'.")
        return False
    print(f"\nWord: {word.strip().lower()}")
    print(f"Origin language: {entry['origin']}")
    print(f"Root: {entry['root']}")
    print(f"Story: {entry['story']}")
    print(f"Related words: {', '.join(entry['related'])}")
    return True


def list_by_origin(language):
    """List all words from a given origin language."""
    matches = [w for w, e in ETYMOLOGIES.items() if language.lower() in e["origin"].lower()]
    if not matches:
        print(f"No words from '{language}' in the collection.")
        return []
    print(f"\nWords from {language}: {', '.join(sorted(matches))}")
    return matches


def demo():
    print("=== Etymology Explorer (demo) ===")
    explore("philosophy")
    explore("shampoo")
    list_by_origin("Greek")
    print(f"\nTotal words in the collection: {len(ETYMOLOGIES)}")


def interactive():
    print("=== Etymology Explorer ===")
    print("Type a word, 'origin <language>', 'list', or 'quit'.")
    while True:
        command = input("\n> ").strip()
        if command.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break
        if command.lower() == "list":
            for word in sorted(ETYMOLOGIES):
                print(f"  - {word} ({ETYMOLOGIES[word]['origin']})")
            continue
        if command.lower().startswith("origin "):
            list_by_origin(command[7:])
            continue
        if command:
            explore(command)


def main():
    parser = argparse.ArgumentParser(description="Explore word origins.")
    parser.add_argument("word", nargs="?", help="word to explore")
    parser.add_argument("--demo", action="store_true", help="run a non-interactive demo")
    args = parser.parse_args()
    if args.demo:
        demo()
    elif args.word:
        explore(args.word)
    else:
        interactive()


if __name__ == "__main__":
    main()
