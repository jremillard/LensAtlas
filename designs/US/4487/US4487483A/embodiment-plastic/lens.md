# Compact mirror lens for night glasses, three plastic lenses, scaled to 100 mm

- lens: US4487483A/embodiment-plastic
- source: US4487483A
- example: Embodiment 2, in text.md
- type: telescope mirrors and lenses
- elements: 3
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A short and bright mirror lens for night vision glasses. The light goes through a weak front lens to
a ring mirror on the back of a second lens, comes back to a small flat mirror on the back of the
front lens, and leaves through a field lens and the middle of the second lens. All parts are of
plastic, which makes it light and cheap.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The patent names only the materials. The refractive indices are usual values for SAN (1.567) and
  PMMA (1.4918).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 349.196 | 6 | 1.567 / 34.8 | plastic SAN, front lens |
| 2 | sphere | infinity | 47.5 | air |  |
| 3 | sphere | -129.346 | 7.16 | 1.4918 / 57.4 | acrylic glass (PMMA), negative lens |
| 4 | sphere | -203.33 | -7.16 | mirror | main mirror, ring on the back of the negative lens |
| 5 | sphere | -129.346 | -47.5 | air |  |
| 6 | sphere | infinity | 42.44 | mirror | counter mirror on the back of the front lens |
| 7 | sphere | 34.022 | 3.92 | 1.4918 / 57.4 | acrylic glass (PMMA), field lens |
| 8 | sphere | -246.465 | 1.14 | air |  |
| 9 | sphere | -129.346 | 7.16 | 1.4918 / 57.4 | acrylic glass (PMMA), middle of the negative lens |
| 10 | sphere | -203.33 | 2.68352 | air |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.2 | printed | text, "based on a focal length equal to the unit" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for the focal length 1. They are multiplied by 100 here, so the focal
  length is 100 mm.
- The distance between the front lens and the negative lens is not printed; it is d6 + d7 + d8.
- The image distance is not printed; 2.684 mm behind the last surface is calculated. The text says
  that the image is outside the negative lens.
- Light passes the negative lens three times, so its surfaces are listed three times.
- The table was read by an AI from the text of the patent and traced before it was taken.
