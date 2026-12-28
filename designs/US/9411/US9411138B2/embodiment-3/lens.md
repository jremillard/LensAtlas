# Zoom lens, 22 elements, 51.503 to 145.403 mm, f/2.9

- lens: US9411138B2/embodiment-3
- source: US9411138B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.503 to 145.403
- f_number: 2.9
- half_field_deg: 7.99 to 2.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Telephoto zoom lens system and
electronic apparatus including the same". It has 22 elements with spherical surfaces only. The focal
length is 51.503 to 145.403 mm at f/2.9, with a half field of 7.99 to 2.76 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d20 |
|---|---|---|---|---|---|---|
| 1 | 51.503 | 2.9 | 7.985 | 2.503731 | 17.05882 | 20.836236 |
| 2 | 76.155 | 2.9 | 5.34 | 18.441625 | 13.549924 | 8.407237 |
| 3 | 145.403 | 2.9 | 2.76 | 34.379519 | 3.670568 | 2.348699 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.206 | 1.78 | 1.71736 / 29.5 | element 1 |
| 2 | 58.28 | 6.04 | 1.497 / 81.61 | element 2 |
| 3 | 178.942 | 0.1 | air |  |
| 4 | 76.083 | 6 | 1.497 / 81.61 | element 3 |
| 5 | 888.184 | 0.1 | air |  |
| 6 | 76.083 | 5.7 | 1.497 / 81.61 | element 4 |
| 7 | 784.1 | d7 | air |  |
| 8 | -345.084 | 4.09 | 1.90366 / 31.31 | element 5 |
| 9 | -45.819 | 1.5 | 1.7433 / 49.22 | element 6 |
| 10 | 48.413 | 2.484 | air |  |
| 11 | -180.95 | 0.82 | 1.7725 / 49.62 | element 7 |
| 12 | 28.716 | 4.15 | 1.84666 / 23.78 | element 8 |
| 13 | 235.518 | 11.951491 | air |  |
| 14 | -37.308 | 1 | 1.7725 / 49.62 | element 9 |
| 15 | 221.879 | d15 | air |  |
| 16 | -255.488 | 3 | 1.7725 / 49.62 | element 10 |
| 17 | -64.046 | 0.1 | air |  |
| 18 | 88.466 | 6.07 | 1.63854 / 55.45 | element 11 |
| 19 | -34.873 | 1 | 1.84666 / 23.78 | element 12 |
| 20 | -99.602 | d20 | air |  |
| 21 | infinity | 0.65 | air | stop |
| 22 | 36.311 | 4.71 | 1.497 / 81.61 | element 13 |
| 23 | -390.307 | 0.1 | air |  |
| 24 | 47.574 | 3.5 | 1.7725 / 49.62 | element 14 |
| 25 | 67.601 | 9.212 | air |  |
| 26 | 92.107 | 4.13 | 1.80518 / 25.46 | element 15 |
| 27 | -39.626 | 0.8 | 1.6398 / 34.57 | element 16 |
| 28 | 59.936 | 2.924 | air |  |
| 29 | -78.496 | 0.8 | 1.70154 / 41.15 | element 17 |
| 30 | 31.743 | 2.526 | air |  |
| 31 | 77.225 | 2.98 | 1.54814 / 45.82 | element 18 |
| 32 | -77.225 | 0.1 | air |  |
| 33 | 135.508 | 5.8 | 1.497 / 81.61 | element 19 |
| 34 | -19.159 | 1 | 1.84666 / 23.78 | element 20 |
| 35 | -226.873 | 9.493 | air |  |
| 36 | 53.142 | 4.56 | 1.84666 / 23.78 | element 21 |
| 37 | -53.142 | 0.54 | air |  |
| 38 | -43.007 | 1.28 | 1.7725 / 49.62 | element 22 |
| 39 | 500 | 25.610723 | air |  |
| 40 | infinity | 2 | 1.5168 / 64.2 |  |
| 41 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.503 | mm | 0.206 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 76.155 | mm | 0.305 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 145.403 | mm | 0.582 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
