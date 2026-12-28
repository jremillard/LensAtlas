# Zoom lens, 20 elements, 51.46 to 145.498 mm, f/2.84 to 2.9

- lens: US9411138B2/embodiment-4
- source: US9411138B2
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.46 to 145.498
- f_number: 2.84 to 2.9
- half_field_deg: 7.97 to 2.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Telephoto zoom lens system and
electronic apparatus including the same". It has 20 elements with spherical surfaces only. The focal
length is 51.46 to 145.498 mm at f/2.84 to 2.9, with a half field of 7.97 to 2.76 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 51.46 | 2.84 | 7.975 | 2 | 7.48099 | 17.035759 | 26.300251 |
| 2 | 76.488 | 2.87 | 5.315 | 19.210424 | 6.540927 | 13.495115 | 13.570535 |
| 3 | 145.498 | 2.9 | 2.76 | 36.420848 | 11.82175 | 3.574652 | 0.99975 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.909 | 1.79 | 1.80518 / 25.46 | element 1 |
| 2 | 52.181 | 8.18 | 1.497 / 81.61 | element 2 |
| 3 | 791.13 | 0.1 | air |  |
| 4 | 64.878 | 6.93 | 1.497 / 81.61 | element 3 |
| 5 | infinity | d5 | air |  |
| 6 | -1000 | 4.17 | 1.90366 / 31.31 | element 4 |
| 7 | -41.887 | 1.5 | 1.7433 / 49.22 | element 5 |
| 8 | 48.379 | 2.768 | air |  |
| 9 | -78.419 | 1 | 1.7725 / 49.62 | element 6 |
| 10 | 27.71 | 4.79 | 1.84666 / 23.78 | element 7 |
| 11 | 1000 | d11 | air |  |
| 12 | -40.087 | 1 | 1.6968 / 55.46 | element 8 |
| 13 | 132.285 | d13 | air |  |
| 14 | infinity | 3 | 1.7725 / 49.62 | element 9 |
| 15 | -54.56 | 0.1 | air |  |
| 16 | 62.811 | 5.78 | 1.58913 / 61.25 | element 10 |
| 17 | -40.221 | 1 | 1.84666 / 23.78 | element 11 |
| 18 | -689.578 | d18 | air |  |
| 19 | infinity | 2 | air | stop |
| 20 | 44.256 | 4.78 | 1.497 / 81.61 | element 12 |
| 21 | -118.533 | 0.1 | air |  |
| 22 | 35.481 | 3.5 | 1.7725 / 49.62 | element 13 |
| 23 | 44.458 | 15.232 | air |  |
| 24 | -131.44 | 3.88 | 1.84666 / 23.78 | element 14 |
| 25 | -27.805 | 0.84 | 1.72342 / 37.99 | element 15 |
| 26 | 28.592 | 4.062 | air |  |
| 27 | 56.267 | 3.29 | 1.76182 / 26.61 | element 16 |
| 28 | infinity | 0.1 | air |  |
| 29 | 89.591 | 5.8 | 1.497 / 81.61 | element 17 |
| 30 | -20.179 | 1 | 1.84666 / 23.78 | element 18 |
| 31 | infinity | 3.688 | air |  |
| 32 | 58.62 | 4.2 | 1.84666 / 23.78 | element 19 |
| 33 | -58.62 | 1.28 | 1.7725 / 49.62 | element 20 |
| 34 | 496.812 | 26.323 | air |  |
| 35 | infinity | 2 | 1.5168 / 64.2 |  |
| 36 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.46 | mm | 0.206 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 76.488 | mm | 0.306 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 145.498 | mm | 0.582 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
