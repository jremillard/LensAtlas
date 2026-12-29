# Camera lens, 6 elements, 85 mm, f/1.8

- lens: US4812027A/embodiment-1
- source: US4812027A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 85
- f_number: 1.8
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Gauss type near focus lens". It has 6 elements
with spherical surfaces only. The focal length is 85 mm at f/1.8, with a half field of 14 degrees.
The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | d6 | d12 |
|---|---|---|---|---|---|---|
| 1 | 85 | 1.8 | 14 | infinity | 27.633 | 38.206572 |
| 2 | not given | not given | not given | 747.8515 | 14.9713 | 50.8697 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.082 | 8.8 | 1.76684 / 46.76 | element 1 |
| 2 | 214.882 | 0.2 | air |  |
| 3 | 32.583 | 7.8 | 1.72 / 50.28 | element 2 |
| 4 | 61.173 | 1.6 | air |  |
| 5 | 112.4 | 3.2 | 1.7847 / 26.07 | element 3 |
| 6 | 21.331 | d6 | air |  |
| 7 | -24.8 | 2.4 | 1.62588 / 35.64 | element 4 |
| 8 | -104.881 | 2 | air |  |
| 9 | -69.065 | 5 | 1.6935 / 53.76 | element 5 |
| 10 | -30.448 | 0.2 | air |  |
| 11 | 87.287 | 5 | 1.76684 / 46.76 | element 6 |
| 12 | -125.021 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 85 | mm | 0.5 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.208 | mm | 0.153 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the front and the rear group, which is a variable space.
- Position 2 is the near end of the focusing range. The object distance is not printed there; the
  one given puts the image at the printed Bf, 50.8697. The text says that the lens focuses down to
  about 0.85 m.
