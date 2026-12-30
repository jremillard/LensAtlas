# Zoom lens, 20 elements, 25.75 to 340.01 mm, f/3.6 to 5.6

- lens: US7813051B2/embodiment-3
- source: US7813051B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.75 to 340.01
- f_number: 3.6 to 5.6
- half_field_deg: 30 to 2.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "High zoom-ratio zoom lens system". It has 20
elements with spherical surfaces only. The focal length is 25.75 to 340.01 mm at f/3.6 to 5.6, with
a half field of 30 to 2.4 degrees. The table gives 3 positions.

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
| 1 | 25.75 | 3.6 | 30 | 1.5 | 34.51 | 8.6 | 2.75 | 33.51 | 39.915911 |
| 2 | 100 | 5.1 | 8 | 51.94 | 14.84 | 5.16 | 6.79 | 13.84 | 61.80633 |
| 3 | 340.01 | 5.6 | 2.4 | 83.84 | 3 | 1.86 | 5.18 | 2 | 71.780992 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.426 | 2.8 | 1.834 / 37.2 | element 1 |
| 2 | 73.856 | 0.1 | air |  |
| 3 | 72.557 | 10 | 1.497 / 81.6 | element 2 |
| 4 | -498.431 | 0.1 | air |  |
| 5 | 70.555 | 8.4 | 1.497 / 81.6 | element 3 |
| 6 | 300.621 | d6 | air |  |
| 7 | 41.758 | 1.3 | 1.804 / 46.6 | element 4 |
| 8 | 21.44 | 4.4 | air |  |
| 9 | 198.799 | 1.2 | 1.788 / 47.4 | element 5 |
| 10 | 20.146 | 7 | 1.72151 / 29.2 | element 6 |
| 11 | 79.145 | 2.7 | air |  |
| 12 | -28.646 | 1.2 | 1.7725 / 49.6 | element 7 |
| 13 | 26.899 | 3.5 | 1.80518 / 25.4 | element 8 |
| 14 | -932.936 | d14 | air |  |
| 15 | 28.891 | 3.6 | 1.60311 / 60.7 | element 9 |
| 16 | -70.068 | 0.1 | air |  |
| 17 | 50.337 | 3.5 | 1.497 / 81.6 | element 10 |
| 18 | -35.49 | 1.2 | 1.85026 / 32.3 | element 11 |
| 19 | -573.267 | 2 | air |  |
| 20 | -35.977 | 1.2 | 1.7432 / 49.3 | element 12 |
| 21 | 20.806 | 3.2 | 1.7495 / 35.3 | element 13 |
| 22 | 122.185 | d22 | air |  |
| 23 | 1230.81 | 5.4 | 1.53113 / 62.4 | element 14 |
| 24 | -28.521 | 0.2 | air |  |
| 25 | 60.897 | 2.9 | 1.618 / 63.4 | element 15 |
| 26 | -136.558 | 0.1 | air |  |
| 27 | 27.44 | 6.7 | 1.48749 / 70.2 | element 16 |
| 28 | -27.871 | 1.2 | 1.801 / 35 | element 17 |
| 29 | 127.43 | d29 | air |  |
| 30 | -87.512 | 1.2 | 1.804 / 46.6 | element 18 |
| 31 | 36.923 | 5.3 | air |  |
| 32 | 1651.831 | 1.2 | 1.8044 / 39.6 | element 19 |
| 33 | 28.689 | 0.1 | air |  |
| 34 | 27.424 | 4.9 | 1.6668 / 33 | element 20 |
| 35 | -44.982 | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.75 | mm | 0.103 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.9 | mm | 0.16 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 61.83 | mm | 0.247 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 340.01 | mm | 1.36 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 71.82 | mm | 0.287 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 1.00 in front of surface 15. The column s14 is d14 less 1.00.
