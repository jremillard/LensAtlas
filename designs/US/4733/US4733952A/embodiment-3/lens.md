# Zoom lens, 8 elements, 36 to 68 mm, f/3.4 to 4.7

- lens: US4733952A/embodiment-3
- source: US4733952A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.4 to 4.7
- half_field_deg: 32.3 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Small zoom lens". It has 8 elements with
spherical surfaces only. The focal length is 36 to 68 mm at f/3.4 to 4.7, with a half field of 32.3
to 17.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.4 | 32.3 | 22.682 | 0.989 | 39.405145 |
| 2 | 49.477 | not given | not given | 9.949 | 4.848 | 45.239122 |
| 3 | 68 | 4.7 | 17.7 | 0.66 | 10.288 | 53.484375 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.574 | 1.88 | 1.6968 / 55.5 | element 1 |
| 2 | 17.315 | 7.5 | air |  |
| 3 | -142.417 | 1.84 | 1.6968 / 55.5 | element 2 |
| 4 | 145.938 | 0.46 | air |  |
| 5 | 23.437 | 2.97 | 1.76182 / 26.6 | element 3 |
| 6 | 31.219 | d6 | air |  |
| 7 | 24.748 | 2.99 | 1.713 / 53.9 | element 4 |
| 8 | -712.429 | 1.98 | air |  |
| 9 | 17.213 | 3.1 | 1.713 / 53.9 | element 5 |
| 10 | 32.004 | 0.97 | air |  |
| 11 | -379.221 | 3 | 1.80518 / 25.5 | element 6 |
| 12 | 15.163 | 3.06 | air |  |
| 13 | 156.379 | 2.67 | 1.68893 / 31.2 | element 7 |
| 14 | -36.529 | d14 | air |  |
| 15 | 36.62 | 2.09 | 1.5168 / 64.2 | element 8 |
| 16 | 52.1 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.35 | mm | 0.157 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 49.477 | mm | 0.198 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.14 | mm | 0.181 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.5 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.3 | mm | 0.213 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
