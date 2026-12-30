# Zoom lens, 13 elements, 9.228 to 43.839 mm, f/1.26 to 1.45

- lens: US4368954A/example-3
- source: US4368954A
- example: EXAMPLE 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.228 to 43.839
- f_number: 1.26 to 1.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for television and film cameras with four groups: the front group for focusing,
two groups that move for zooming and a fixed group behind the diaphragm. It was designed to be
short.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d13 | d24 |
|---|---|---|---|---|---|---|
| 1 | 9.228 | 1.26 | 1.495 | 20.976 | 7.32 | 9.090557 |
| 2 | 20.111 | not given | 14.24 | 15.134 | 7.32 | 9.09043 |
| 3 | 43.839 | 1.45 | 20.089 | 2.396 | 7.32 | 9.090317 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.146 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 35.583 | 7.87 | 1.58913 / 61.1 | element 2 |
| 3 | -103.996 | 0.1 | air |  |
| 4 | 27.917 | 4.07 | 1.58913 / 61.1 | element 3 |
| 5 | 95.165 | d5 | air |  |
| 6 | 363.049 | 0.9 | 1.6935 / 53.2 | element 4 |
| 7 | 12.195 | 2.61 | air |  |
| 8 | -16.671 | 0.9 | 1.6935 / 53.2 | element 5 |
| 9 | 13.785 | 2.79 | 1.80518 / 25.4 | element 6 |
| 10 | -7680.848 | d10 | air |  |
| 11 | 40.338 | 5.19 | 1.62374 / 47.1 | element 7 |
| 12 | -18.085 | 0.9 | 1.80518 / 25.4 | element 8 |
| 13 | -42.664 | d13 | air |  |
| 14 | infinity | 1.68 | air | stop |
| 15 | 17.194 | 3.77 | 1.7725 / 49.6 | element 9 |
| 16 | 198.428 | 3.27 | air |  |
| 17 | -20.139 | 3.01 | 1.80518 / 25.4 | element 10 |
| 18 | 68.329 | 3.11 | air |  |
| 19 | 100.766 | 4.56 | 1.65844 / 50.9 | element 11 |
| 20 | -19.422 | 0.21 | air |  |
| 21 | 18.996 | 3.68 | 1.7725 / 49.6 | element 12 |
| 22 | -50.617 | 1.81 | air |  |
| 23 | -17.626 | 0.8 | 1.84666 / 23.9 | element 13 |
| 24 | -181.929 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.228 | mm | 0.0369 | printed | EXAMPLE 3 in text.md |
| f_2 | focal length | position 2 | 20.111 | mm | 0.0804 | printed | EXAMPLE 3 in text.md |
| f_3 | focal length | position 3 | 43.839 | mm | 0.175 | printed | EXAMPLE 3 in text.md |
| f_IV | focal length of the group behind the diaphragm |  | 20.292 | mm | 0.03 | printed | EXAMPLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the index of the glass behind a surface one line lower, beside the next surface:
  n_1 is the air in front of the lens.
- The printed focal lengths of the four groups are 41.645, -10.801, 41.999, 20.292.
- The table was read by an AI from the text of the patent and traced before it was taken.
