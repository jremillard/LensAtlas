# Zoom lens, 14 elements, 100 to 300 mm, f/4.5

- lens: US4641928A/embodiment-1
- source: US4641928A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 100 to 300
- f_number: 4.5
- half_field_deg: 12.4 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kokagu K. K. from the patent "Four-group telephoto zoom lens". It has 14
elements with spherical surfaces only. The focal length is 100 to 300 mm at f/4.5, with a half field
of 12.4 to 4.1 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 4.5 | 12.4 | 1.832 | 38.297 | 27.493 | 59.17604 |
| 2 | 300 | 4.5 | 4.1 | 61.287 | 0.476 | 5.86 | 59.174679 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.082 | 2 | 1.7552 / 27.64 | element 1 |
| 2 | 78.651 | 9.8 | 1.48749 / 70.24 | element 2 |
| 3 | -3525 | 0.2 | air |  |
| 4 | 114.236 | 7.2 | 1.48749 / 70.24 | element 3 |
| 5 | -880.949 | d5 | air |  |
| 6 | -900.12 | 3.2 | 1.7552 / 27.64 | element 4 |
| 7 | -88.996 | 1.25 | 1.77279 / 49.44 | element 5 |
| 8 | 61.688 | 5.3 | air |  |
| 9 | -65.175 | 1.25 | 1.6516 / 58.54 | element 6 |
| 10 | 50.99 | 4.1 | 1.80518 / 25.36 | element 7 |
| 11 | 277.551 | d11 | air |  |
| 12 | 167.997 | 7 | 1.67003 / 47.05 | element 8 |
| 13 | -39.623 | 1 | 1.80518 / 25.36 | element 9 |
| 14 | -90.872 | d14 | air |  |
| 15 | 51.82 | 5.5 | 1.6935 / 53.76 | element 10 |
| 16 | 301.883 | 5.5 | air |  |
| 17 | -200.049 | 4 | 1.50137 / 56.46 | element 11 |
| 18 | -75.908 | 2 | air |  |
| 19 | -82.508 | 2.4 | 1.7552 / 27.64 | element 12 |
| 20 | -1103.51 | 60.5 | air |  |
| 21 | -27.353 | 2.5 | 1.79668 / 45.52 | element 13 |
| 22 | -49.162 | 0.2 | air |  |
| 23 | 130.036 | 4 | 1.62004 / 36.34 | element 14 |
| 24 | -141.516 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 59.175 | mm | 0.237 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 300 | mm | 1.2 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 59.175 | mm | 0.237 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
