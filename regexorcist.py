#!/usr/bin/env python3
"""
RegExorcist - Banishes regex demons from your code
When your regex works but you don't know why, or doesn't work and you're about to cry.
"""
import re
import sys

def regexorcist(pattern, test_strings):
    """
    Exorcises regex patterns by showing what they ACTUALLY match.
    Returns: A confession of what the regex really does.
    """
    print(f"\n🔮 Summoning pattern: {pattern}")
    print("=" * 50)
    
    try:
        compiled = re.compile(pattern)
    except re.error as e:
        print(f"💀 Demon syntax error: {e}")
        return
    
    # The confession - what does this regex REALLY do?
    print("📜 The pattern confesses:")
    print(f"  • Uses flags: {compiled.flags}")
    print(f"  • Has {compiled.groups} capture group{'s' if compiled.groups != 1 else ''}")
    print(f"  • Group names: {list(compiled.groupindex.keys()) or 'None'}")
    
    # Test against provided strings
    print("\n🧪 Testing against strings:")
    for i, test_str in enumerate(test_strings, 1):
        match = compiled.search(test_str)
        if match:
            print(f"  {i}. ✅ '{test_str}' - MATCHES")
            if match.groups():
                print(f"     Groups captured: {match.groups()}")
            if match.groupdict():
                print(f"     Named groups: {match.groupdict()}")
        else:
            print(f"  {i}. ❌ '{test_str}' - NO MATCH")
    
    # Show the demon's true form
    print("\n👁️  The regex's soul laid bare:")
    print(f"  Raw pattern: {repr(pattern)}")
    print(f"  Length: {len(pattern)} characters")
    print(f"  Special chars: {sum(1 for c in pattern if c in '.^$*+?{}[]\\|()')}")
    
    # Wisdom (or warnings)
    print("\n📖 Words of wisdom:")
    if len(pattern) > 50:
        print("  Your regex is longer than some functions. Maybe split it?")
    if pattern.count('.*') > 2:
        print("  Using '.*' like it's free candy. Greedy much?")
    if '|' in pattern and pattern.count('|') > 3:
        print("  So many ORs! Is this regex or a choose-your-own-adventure?")
    if not any(c.isalpha() for c in pattern):
        print("  No letters? Are you matching passwords or hieroglyphics?")
    
    print("=" * 50)
    print("✨ The demon has been exorcised! (Or at least understood)")


def main():
    """Main ritual to banish regex demons."""
    if len(sys.argv) < 3:
        print("Usage: python regexorcist.py 'regex-pattern' 'test1' 'test2' ...")
        print("Example: python regexorcist.py '\\d{3}-\\d{2}-\\d{4}' '123-45-6789' 'abc-def-ghij'")
        sys.exit(1)
    
    pattern = sys.argv[1]
    test_strings = sys.argv[2:]
    
    regexorcist(pattern, test_strings)

if __name__ == "__main__":
    main()
