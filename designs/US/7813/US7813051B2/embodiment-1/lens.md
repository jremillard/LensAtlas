# Zoom lens, 20 elements, 25.75 to 340.01 mm, f/3.6 to 5.8

- lens: US7813051B2/embodiment-1
- source: US7813051B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.75 to 340.01
- f_number: 3.6 to 5.8
- half_field_deg: 29.7 to 2.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "High zoom-ratio zoom lens system". It has 20
elements with spherical surfaces only. The focal length is 25.75 to 340.01 mm at f/3.6 to 5.8, with
a half field of 29.7 to 2.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 14, at the distance s14 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d22 | d29 | s14 | d35 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 25.75 | 3.6 | 29.7 | 1.5 | 39.68 | 9.35 | 5.92 | 38.68 | 37.007196 |
| 2 | 100 | 5.4 | 7.9 | 43.53 | 16.92 | 5.44 | 7.51 | 15.92 | 67.066235 |
| 3 | 340.01 | 5.8 | 2.4 | 76.18 | 3 | 1.86 | 1.3 | 2 | 79.328021 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.289 | 2.8 | 1.834 / 37.2 | element 1 |
| 2 | 73.373 | 0.1 | air |  |
| 3 | 73.067 | 9.9 | 1.497 / 81.6 | element 2 |
| 4 | -401.55 | 0.1 | air |  |
| 5 | 67.171 | 7.8 | 1.497 / 81.6 | element 3 |
| 6 | 316.145 | d6 | air |  |
| 7 | 46.523 | 1.3 | 1.834 / 37.2 | element 4 |
| 8 | 21.484 | 4.2 | air |  |
| 9 | 250.065 | 1.2 | 1.7725 / 49.6 | element 5 |
| 10 | 40.012 | 2.9 | 1.74077 / 27.8 | element 6 |
| 11 | 89.138 | 5 | air |  |
| 12 | -29.753 | 1.3 | 1.7725 / 49.6 | element 7 |
| 13 | 24.12 | 3.5 | 1.80518 / 25.4 | element 8 |
| 14 | -183.567 | d14 | air |  |
| 15 | 28.031 | 3.6 | 1.5924 / 68.3 | element 9 |
| 16 | -69.503 | 0.1 | air |  |
| 17 | 51.004 | 3.5 | 1.497 / 81.6 | element 10 |
| 18 | -35.596 | 1.2 | 1.834 / 37.2 | element 11 |
| 19 | -1912.263 | 2 | air |  |
| 20 | -36.262 | 1.2 | 1.744 / 44.8 | element 12 |
| 21 | 20.644 | 3.1 | 1.801 / 35 | element 13 |
| 22 | 95.966 | d22 | air |  |
| 23 | -3510.212 | 6.3 | 1.53172 / 48.9 | element 14 |
| 24 | -29 | 1.2 | air |  |
| 25 | 64.665 | 3 | 1.618 / 63.4 | element 15 |
| 26 | -151.192 | 0.1 | air |  |
| 27 | 28.441 | 5.3 | 1.48749 / 70.2 | element 16 |
| 28 | -27.016 | 1.2 | 1.801 / 35 | element 17 |
| 29 | 120.479 | d29 | air |  |
| 30 | -96.004 | 1.2 | 1.804 / 46.6 | element 18 |
| 31 | 38.687 | 1.3 | air |  |
| 32 | 1678.734 | 1.2 | 1.8061 / 40.9 | element 19 |
| 33 | 30.259 | 0.1 | air |  |
| 34 | 28.292 | 4.1 | 1.6727 / 32.1 | element 20 |
| 35 | -49.617 | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.75 | mm | 0.103 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37 | mm | 0.148 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 67.05 | mm | 0.268 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 340.01 | mm | 1.36 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 79.32 | mm | 0.317 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 1.00 in front of surface 15. The column s14 is d14 less 1.00.
