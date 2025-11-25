import re

def fix_string(input_text):
    """
    Ensures each line in the input string ends with a period (.) 
    and appends lines with fewer than three sentences as they are.
    """
    lines = input_text.splitlines()
    fixed_lines = []
    
    for line in lines:
        # Strip leading/trailing whitespace
        line = line.strip()
        if not line:
            continue
        
        # Ensure the line ends with a period
        if not line.endswith('.'):
            sentences = re.split(r'(?<=[.!?]) +', line)
            while len(sentences) < 3 and lines:
                next_line = lines.pop(0).strip()
                if next_line:
                    sentences.extend(re.split(r'(?<=[.!?]) +', next_line))
            line = ' '.join(sentences[:3])
        
        # Append the line (no skipping)
        fixed_lines.append(line)

    return '\n'.join(fixed_lines)

# Example Usage
input_text = """Clearly the human soul requires realms where it can be at home 
without the gaze of the Other. It claims a certain impermeability. 
Total illumination would scorch it and cause a particular kind of 
spiritual burnout. Only machines are transparent. Eventfulness 
and freedom, which constitute life fundamentally, do not admit 
transparency. Thus, Humboldt also observes of language: 
[A] thing may spring up in man, for which no understanding can dis
cover the reason in previous circumstances; and we should . . . violate, 
indeed, the historical truth of its emergence and change, if we sought 
to exclude from it the possibility of such inexplicable phenomena.4 
The ideology of “postprivacy” proves equally naïve. In the name of 
transparency, it demands completely surrendering the private 
sphere, which is supposed to lead to see-through communication. 
The view rests on several errors. For one, human existence is not 
transparent, even to itself. According to Freud, the ego denies pre
cisely what the unconscious affirms and desires without reserve. 
The id remains largely hidden to the ego. Therefore, a rift runs 
through the human psyche and prevents the ego from agreeing 
even with itself. This fundamental rift renders self-transparency 
impossible. A rift also gapes between people. For this reason, inter
personal transparency proves impossible to achieve. It is also not 
worth trying to do so. The other’s very lack of transparency is what 
keeps the relationship alive. Georg Simmel writes: 
The mere fact of absolute knowledge, of full psychological exploration, 
sobers us even without prior intoxication, paralyzes the vitality of rela
tions. . . . The fertile depth of relationships, which senses and honors 
something more, something final, behind all that is revealed . . . , sim
ply rewards the sensitivity [Zartheit] and self-control that still respects 
inner privacy even in the most intimate, all-consuming relationship, 
which allows the right to secrets to be preserved."""

fixed_text = fix_string(input_text)
print(fixed_text)
