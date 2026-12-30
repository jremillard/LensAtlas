# Zoom lens, 13 elements, 9.228 to 43.805 mm, f/1.26 to 1.45

- lens: US4368954A/example-1
- source: US4368954A
- example: EXAMPLE 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.228 to 43.805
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
| 1 | 9.228 | 1.26 | 1.495 | 21.057 | 14.215 | 9.022435 |
| 2 | 20.09 | not given | 14.229 | 15.225 | 7.313 | 9.022537 |
| 3 | 43.805 | 1.45 | 20.085 | 2.495 | 14.187 | 9.022423 |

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
| 11 | 34.169 | 0.9 | 1.80518 / 25.4 | element 7 |
| 12 | 16.119 | 4.82 | 1.62374 / 47.1 | element 8 |
| 13 | -52.155 | d13 | air |  |
| 14 | infinity | 1.68 | air | stop |
| 15 | 16.283 | 4.35 | 1.6968 / 55.5 | element 9 |
| 16 | 214.442 | 3.63 | air |  |
| 17 | -18.519 | 3.14 | 1.7552 / 27.5 | element 10 |
| 18 | 46.639 | 2.67 | air |  |
| 19 | 103.505 | 3.63 | 1.65844 / 50.9 | element 11 |
| 20 | -18.965 | 0.54 | air |  |
| 21 | 18.834 | 3.7 | 1.883 / 40.8 | element 12 |
| 22 | -47.131 | 1.78 | air |  |
| 23 | -18.952 | 0.8 | 1.92286 / 20.9 | element 13 |
| 24 | 1068.979 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.228 | mm | 0.0369 | printed | EXAMPLE 1 in text.md |
| f_2 | focal length | position 2 | 20.09 | mm | 0.0804 | printed | EXAMPLE 1 in text.md |
| f_3 | focal length | position 3 | 43.805 | mm | 0.175 | printed | EXAMPLE 1 in text.md |
| f_IV | focal length of the group behind the diaphragm |  | 20.291 | mm | 0.03 | printed | EXAMPLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the index of the glass behind a surface one line lower, beside the next surface:
  n_1 is the air in front of the lens.
- The printed focal lengths of the four groups are 41.645, -10.801, 41.986, 20.291.
- The table was read by an AI from the text of the patent and traced before it was taken.
