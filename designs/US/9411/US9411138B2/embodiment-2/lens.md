# Zoom lens, 22 elements, 51.5 to 145.545 mm, f/2.82 to 2.81

- lens: US9411138B2/embodiment-2
- source: US9411138B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.5 to 145.545
- f_number: 2.82 to 2.81
- half_field_deg: 7.98 to 2.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Telephoto zoom lens system and
electronic apparatus including the same". It has 22 elements with spherical surfaces only. The focal
length is 51.5 to 145.545 mm at f/2.82 to 2.81, with a half field of 7.98 to 2.75 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 21 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 51.5 | 2.82 | 7.98 | 2.490146 | 6.583462 | 20.275034 | 22.905358 |
| 2 | 75.341 | 2.81 | 5.4 | 18.310982 | 6.826902 | 15.860953 | 11.255163 |
| 3 | 145.545 | 2.81 | 2.755 | 34.131818 | 13.651683 | 3.466547 | 1.003952 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.781 | 1.78 | 1.71736 / 29.5 | element 1 |
| 2 | 57.207 | 6.67 | 1.497 / 81.61 | element 2 |
| 3 | 239.388 | 0.1 | air |  |
| 4 | 76.561 | 6 | 1.497 / 81.61 | element 3 |
| 5 | 736.955 | 0.1 | air |  |
| 6 | 76.561 | 5.83 | 1.497 / 81.61 | element 4 |
| 7 | 1000 | d7 | air |  |
| 8 | -390.304 | 4.5 | 1.90366 / 31.31 | element 5 |
| 9 | -45.198 | 1.5 | 1.7433 / 49.22 | element 6 |
| 10 | 49.382 | 2.92 | air |  |
| 11 | -126.339 | 1 | 1.7725 / 49.62 | element 7 |
| 12 | 28.731 | 4.59 | 1.84666 / 23.78 | element 8 |
| 13 | 1000 | d13 | air |  |
| 14 | -43.961 | 1 | 1.7725 / 49.62 | element 9 |
| 15 | 155.003 | d15 | air |  |
| 16 | infinity | 3 | 1.7725 / 49.62 | element 10 |
| 17 | -89.46 | 0.1 | air |  |
| 18 | 94.944 | 6.01 | 1.63854 / 55.45 | element 11 |
| 19 | -34.288 | 1 | 1.84666 / 23.78 | element 12 |
| 20 | -106.292 | d20 | air |  |
| 21 | infinity | 2 | air | stop |
| 22 | 35.472 | 4.74 | 1.497 / 81.61 | element 13 |
| 23 | -272.939 | 0.1 | air |  |
| 24 | 41.304 | 3.5 | 1.7725 / 49.62 | element 14 |
| 25 | 55.141 | 5.419 | air |  |
| 26 | 101.31 | 4.19 | 1.80518 / 25.46 | element 15 |
| 27 | -43.463 | 0.8 | 1.6398 / 34.57 | element 16 |
| 28 | 54.237 | 3 | air |  |
| 29 | -97.589 | 0.8 | 1.70154 / 41.15 | element 17 |
| 30 | 33.044 | 3.189 | air |  |
| 31 | 73.896 | 3.17 | 1.54814 / 45.82 | element 18 |
| 32 | -73.896 | 0.1 | air |  |
| 33 | 151.117 | 5.8 | 1.497 / 81.61 | element 19 |
| 34 | -21.941 | 1 | 1.84666 / 23.78 | element 20 |
| 35 | -223.019 | 5.213 | air |  |
| 36 | 58.302 | 4.28 | 1.84666 / 23.78 | element 21 |
| 37 | -58.302 | 0.84 | air |  |
| 38 | -39.223 | 1.28 | 1.7725 / 49.62 | element 22 |
| 39 | 500 | 29.225 | air |  |
| 40 | infinity | 2 | 1.5168 / 64.2 |  |
| 41 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 0.206 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 75.341 | mm | 0.301 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 145.545 | mm | 0.582 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
