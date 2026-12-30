# Zoom lens, 8 elements, 36 to 68 mm

- lens: US4770509A/embodiment-3
- source: US4770509A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.3 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Zoom lens comprising two groups of lenses". It
has 8 elements with spherical surfaces only. The focal length is 36 to 68 mm at f/3.3 to f/4.6. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 |
|---|---|---|---|---|---|
| 1 | 36 | 3.3 | not given | 27.29 | 45.603707 |
| 2 | 50 | not given | not given | 11.462 | 55.016118 |
| 3 | 68 | 4.6 | not given | 0.689 | 67.115978 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.381 | 1.85 | 1.72 / 50.28 | element 1 |
| 2 | 18.185 | 8.15 | air |  |
| 3 | -118.308 | 1.3 | 1.72 / 50.28 | element 2 |
| 4 | 53.83 | 0.45 | air |  |
| 5 | 30.777 | 3.95 | 1.75692 / 31.7 | element 3 |
| 6 | 158.841 | d6 | air |  |
| 7 | 55.458 | 2.65 | 1.6228 / 57.03 | element 4 |
| 8 | -96.637 | 0.1 | air |  |
| 9 | 20.948 | 4.3 | 1.6516 / 58.54 | element 5 |
| 10 | -91.379 | 1.15 | 1.64831 / 33.77 | element 6 |
| 11 | 74.715 | 3.3 | air |  |
| 12 | -68.527 | 2.95 | 1.72825 / 28.34 | element 7 |
| 13 | 20.167 | 2.55 | air |  |
| 14 | 156.718 | 2.75 | 1.64831 / 33.77 | element 8 |
| 15 | -27.568 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
