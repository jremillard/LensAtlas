# Compact mirror lens for night glasses, three glass lenses, scaled to 100 mm

- lens: US4487483A/embodiment-glass
- source: US4487483A
- example: Embodiment 1, in text.md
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
ordinary glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The patent names only the materials. The refractive indices are those of the glasses in the Schott
  catalog.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 364.692 | 6 | 1.58267 / 46.47 | glass BaF3, front lens |
| 2 | sphere | infinity | 47.13 | air |  |
| 3 | sphere | -138.651 | 7.42 | 1.5168 / 64.17 | glass BK7, negative lens |
| 4 | sphere | -206.323 | -7.42 | mirror | main mirror, ring on the back of the negative lens |
| 5 | sphere | -138.651 | -47.13 | air |  |
| 6 | sphere | infinity | 42.13 | mirror | counter mirror on the back of the front lens |
| 7 | sphere | 36.469 | 3.94 | 1.5168 / 64.17 | glass BK7, field lens |
| 8 | sphere | -264.195 | 1.06 | air |  |
| 9 | sphere | -138.651 | 7.42 | 1.5168 / 64.17 | glass BK7, middle of the negative lens |
| 10 | sphere | -206.323 | 1.9188 | air |  |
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
- The image distance is not printed; 1.919 mm behind the last surface is calculated. The text says
  that the image is outside the negative lens.
- Light passes the negative lens three times, so its surfaces are listed three times.
- The table was read by an AI from the text of the patent and traced before it was taken.
