# Zoom lens, 20 elements, 25.75 to 340.01 mm, f/3.6 to 5.8

- lens: US7813051B2/embodiment-6
- source: US7813051B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.75 to 340.01
- f_number: 3.6 to 5.8
- half_field_deg: 29.9 to 2.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "High zoom-ratio zoom lens system". It has 20
elements with spherical surfaces only. The focal length is 25.75 to 340.01 mm at f/3.6 to 5.8, with
a half field of 29.9 to 2.4 degrees. The table gives 3 positions.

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
| 1 | 25.75 | 3.6 | 29.9 | 1.5 | 42.27 | 7.67 | 3.9 | 41.27 | 37.96504 |
| 2 | 100 | 5.3 | 8 | 43.54 | 17.08 | 4.33 | 5.9 | 16.08 | 64.829611 |
| 3 | 340.01 | 5.8 | 2.4 | 75.55 | 3 | 1.86 | 2 | 2 | 76.611309 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.711 | 2.8 | 1.834 / 37.2 | element 1 |
| 2 | 72.861 | 0.1 | air |  |
| 3 | 73.688 | 9.9 | 1.497 / 81.6 | element 2 |
| 4 | -482.747 | 0.1 | air |  |
| 5 | 62.76 | 7.8 | 1.497 / 81.6 | element 3 |
| 6 | 269.944 | d6 | air |  |
| 7 | 51.344 | 1.3 | 1.834 / 37.2 | element 4 |
| 8 | 23.075 | 5.37 | air |  |
| 9 | 487.625 | 1.2 | 1.7725 / 49.6 | element 5 |
| 10 | 32.613 | 2.9 | 1.74067 / 27.3 | element 6 |
| 11 | 105.151 | 8.03 | air |  |
| 12 | -29.576 | 1.3 | 1.7725 / 49.6 | element 7 |
| 13 | 28.452 | 3.5 | 1.80518 / 25.4 | element 8 |
| 14 | -131.645 | d14 | air |  |
| 15 | 28.88 | 3.6 | 1.5924 / 68.3 | element 9 |
| 16 | -65.446 | 0.1 | air |  |
| 17 | 51.099 | 3.5 | 1.497 / 81.6 | element 10 |
| 18 | -35.322 | 1.2 | 1.834 / 37.2 | element 11 |
| 19 | -3963.409 | 2 | air |  |
| 20 | -35.933 | 1.2 | 1.74382 / 45.2 | element 12 |
| 21 | 20.754 | 3.1 | 1.801 / 35 | element 13 |
| 22 | 100.751 | d22 | air |  |
| 23 | 2126.391 | 8.34 | 1.53953 / 47.2 | element 14 |
| 24 | -28.862 | 1.5 | air |  |
| 25 | 60.775 | 2.98 | 1.618 / 63.4 | element 15 |
| 26 | -128.808 | 0.1 | air |  |
| 27 | 27.339 | 5.5 | 1.48749 / 70.2 | element 16 |
| 28 | -27.389 | 1.2 | 1.80134 / 32.8 | element 17 |
| 29 | 135.247 | d29 | air |  |
| 30 | -78.068 | 1.2 | 1.804 / 46.6 | element 18 |
| 31 | 35.962 | 1.3 | air |  |
| 32 | -358.272 | 1.2 | 1.8061 / 40.9 | element 19 |
| 33 | 30.495 | 0.1 | air |  |
| 34 | 27.21 | 4.1 | 1.6727 / 32.1 | element 20 |
| 35 | -60.523 | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.75 | mm | 0.103 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.96 | mm | 0.152 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 64.82 | mm | 0.259 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 340.01 | mm | 1.36 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 76.63 | mm | 0.307 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 1.00 in front of surface 15. The column s14 is d14 less 1.00.
