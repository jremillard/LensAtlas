# Zoom lens, 15 elements, 152.9 to 294 mm, f/5.7

- lens: US6778329B2/embodiment-1-lens-table-2
- source: US6778329B2
- example: Embodiment 1 lens table 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 152.9 to 294
- f_number: 5.7
- half_field_deg: 12.9 to 6.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 152.9 to 294 mm at f/5.7, with a half field of 12.9 to
6.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d28 |
|---|---|---|---|---|---|---|
| 1 | 152.9 | 5.7 | 12.9 | 2 | 36.88 | 103.933251 |
| 2 | 200 | 5.7 | 9.8 | 9.97 | 24.58 | 108.261452 |
| 3 | 294 | 5.7 | 6.6 | 17.29 | 4.03 | 121.502405 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.865 | 2.6 | 1.6668 / 33 | element 1 |
| 2 | 81 | 0.2 | air |  |
| 3 | 84.918 | 9.11 | 1.497 / 81.6 | element 2 |
| 4 | -309.662 | 9.12 | air |  |
| 5 | 75.041 | 2.4 | 1.6727 / 32.1 | element 3 |
| 6 | 55.192 | 0.31 | air |  |
| 7 | 55.947 | 8.47 | 1.497 / 81.6 | element 4 |
| 8 | 3397.44 | d8 | air |  |
| 9 | -2677.906 | 1.8 | 1.65844 / 50.9 | element 5 |
| 10 | 55.106 | 4.51 | air |  |
| 11 | -106.761 | 1.8 | 1.60311 / 60.7 | element 6 |
| 12 | 48.831 | 5.1 | 1.80518 / 25.4 | element 7 |
| 13 | -1018.765 | 1.84 | air |  |
| 14 | -96.587 | 1.8 | 1.7725 / 49.6 | element 8 |
| 15 | 304.686 | d15 | air |  |
| 16 | 2250.387 | 2.89 | 1.58913 / 61.2 | element 9 |
| 17 | -147.496 | 0.1 | air |  |
| 18 | 179.118 | 5.96 | 1.51633 / 64.1 | element 10 |
| 19 | -60.468 | 1.8 | 1.74077 / 27.8 | element 11 |
| 20 | -211.101 | 0.1 | air |  |
| 21 | 39.091 | 5.65 | 1.48749 / 70.2 | element 12 |
| 22 | 151.744 | 15.05 | air |  |
| 23 | -4743.008 | 1.8 | 1.80518 / 25.4 | element 13 |
| 24 | 300.763 | 27.44 | air |  |
| 25 | 130.315 | 3 | 1.80518 / 25.4 | element 14 |
| 26 | -778.634 | 8.13 | air |  |
| 27 | -31.387 | 2.2 | 1.834 / 37.2 | element 15 |
| 28 | -50.632 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 152.9 | mm | 0.612 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 103.9 | mm | 0.416 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 108.24 | mm | 0.433 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 121.46 | mm | 0.486 | printed | lens table of Embodiment 1 lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
