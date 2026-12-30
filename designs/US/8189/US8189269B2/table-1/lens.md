# Zoom lens, 15 elements, 206 to 485 mm, f/4.32 to 5.8

- lens: US8189269B2/table-1
- source: US8189269B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 206 to 485
- f_number: 4.32 to 5.8
- half_field_deg: 5.86 to 2.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus equipped
therewith and method for manufacturing the zoom optical system". It has 15 elements with spherical
surfaces only. The focal length is 206 to 485 mm at f/4.32 to 5.8, with a half field of 5.86 to 2.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d16 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 206 | 4.32 | 5.86 | 55.157 | 27.858 | 2 | 40.31 | 46.99865 |
| 2 | 295 | 4.94 | 4.11 | 89.322 | 18.494 | 13.901 | 28.209 | 56.460329 |
| 3 | 485 | 5.8 | 2.5 | 129.916 | 11.795 | 23.749 | 2 | 79.637199 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 244.8444 | 3 | 1.882997 / 40.76 | element 1 |
| 2 | 120.3763 | 9.4429 | 1.49782 / 82.51 | element 2 |
| 3 | 4664.1553 | 0.2 | air |  |
| 4 | 138.3751 | 9.2119 | 1.49782 / 82.51 | element 3 |
| 5 | -1043.5032 | d5 | air |  |
| 6 | -110.9315 | 2.5157 | 1.592701 / 35.3 | element 4 |
| 7 | -64.2071 | 2 | air |  |
| 8 | -76.261 | 1.7 | 1.882997 / 40.76 | element 5 |
| 9 | 68.4216 | 3.2379 | 1.84666 / 23.78 | element 6 |
| 10 | 937.4312 | 12.7829 | air |  |
| 11 | -34.6687 | 1.7 | 1.5168 / 64.11 | element 7 |
| 12 | -42.0244 | d12 | air |  |
| 13 | 828.7768 | 8.8325 | 1.58313 / 59.39 | element 8 |
| 14 | -48.2695 | 2 | 1.84666 / 23.78 | element 9 |
| 15 | -61.3129 | 0.2 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 146.1734 | 2.4455 | 1.48749 / 70.4 | element 10 |
| 18 | 325.8486 | 0.2 | air |  |
| 19 | 79.1135 | 7.4196 | 1.49782 / 82.51 | element 11 |
| 20 | -80.6498 | 2 | 1.882997 / 40.76 | element 12 |
| 21 | -280.2533 | d21 | air |  |
| 22 | 52.9598 | 1.2 | 1.882997 / 40.76 | element 13 |
| 23 | 31.837 | 23.9607 | air |  |
| 24 | -199.9571 | 1.2 | 1.834807 / 42.72 | element 14 |
| 25 | 26.7474 | 6.9869 | 1.90366 / 31.27 | element 15 |
| 26 | 346.7584 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 206 | mm | 0.824 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.997 | mm | 0.188 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 295 | mm | 1.18 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.46 | mm | 0.226 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 485 | mm | 1.94 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 79.635 | mm | 0.319 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
