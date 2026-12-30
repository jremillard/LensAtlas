# Zoom lens, 19 elements, 7.5 to 75 mm

- lens: US3961845A/table-i
- source: US3961845A
- example: Table I, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 7.5 to 75
- half_field_deg: 25.5 to 2.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system". It has 19 elements
with spherical surfaces only. The focal length is 7.5 to 75 mm, with a half field of 25.5 to 2.7
degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 17. No expected value depends on it. The text says only
  that it lies between surfaces 16 and 17.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d16 | d22 | d26 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.5 | not given | 25.5 | 1.067 | 27.82 | 9.631 | 3.5 | 5 | 21.205397 |
| 2 | not given | not given | not given | 15.64 | 12.643 | 10.237 | 1.78 | 6.72 | 21.205083 |
| 3 | not given | not given | not given | 22.651 | 6.157 | 9.71 | 2.76 | 5.74 | 21.205343 |
| 4 | not given | not given | not given | 28.99 | 2.707 | 6.823 | 4.28 | 4.22 | 21.202505 |
| 5 | 75 | not given | 2.7 | 31.48 | 3.506 | 3.532 | 1.88 | 6.62 | 21.203126 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -263.158 | 1.3 | 1.7618 | element 1 |
| 2 | 63.091 | 7.02 | 1.5725 | element 2 |
| 3 | -133.333 | 0.2 | air |  |
| 4 | 76.336 | 4.62 | 1.6935 | element 3 |
| 5 | -256.41 | 0.2 | air |  |
| 6 | 36.496 | 3.15 | 1.6935 | element 4 |
| 7 | 58.824 | d7 | air |  |
| 8 | 28.986 | 1 | 1.6935 | element 5 |
| 9 | 14.245 | 6 | air |  |
| 10 | -29.586 | 0.8 | 1.6935 | element 6 |
| 11 | 29.586 | 2.8 | 1.7847 | element 7 |
| 12 | -51.282 | 0.8 | 1.6935 | element 8 |
| 13 | 44.944 | d13 | air |  |
| 14 | -14.903 | 0.8 | 1.6935 | element 9 |
| 15 | 12.107 | 1.64 | 1.7847 | element 10 |
| 16 | 81.633 | d16 | air |  |
| 17 | 337.268 | 2.4 | 1.5163 | element 11 |
| 18 | -23.627 | 0.2 | air |  |
| 19 | 39.093 | 2.4 | 1.5163 | element 12 |
| 20 | -49.963 | 1 | air |  |
| 21 | -21.115 | 1 | 1.74 | element 13 |
| 22 | -30.626 | d22 | air |  |
| 23 | 16.793 | 3 | 1.5163 | element 14 |
| 24 | -74.349 | 1.2 | air |  |
| 25 | -41.667 | 1 | 1.7495 | element 15 |
| 26 | 31.223 | d26 | air |  |
| 27 | 25.214 | 1 | 1.7408 | element 16 |
| 28 | 16.851 | 1.25 | air |  |
| 29 | 27.647 | 3 | 1.5163 | element 17 |
| 30 | -21.801 | 0.2 | air |  |
| 31 | 20.282 | 2.4 | 1.5163 | element 18 |
| 32 | -25.006 | 1 | 1.744 | element 19 |
| 33 | 182.273 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.5 | mm | 0.051 | printed | lens table of Table I in text.md |
| f_5 | focal length | position 5 | 75 | mm | 0.38 | printed | lens table of Table I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
