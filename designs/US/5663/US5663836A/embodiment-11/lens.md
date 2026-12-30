# Zoom lens, 6 elements, 35 to 70 mm, f/4.6 to 6.58

- lens: US5663836A/embodiment-11
- source: US5663836A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 70
- f_number: 4.6 to 6.58
- half_field_deg: 31.68 to 17.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system comprising two
lens units". It has 6 elements and 4 aspheric surfaces. The focal length is 35 to 70 mm at f/4.6 to
6.58, with a half field of 31.68 to 17.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 |
|---|---|---|---|---|---|
| 1 | 35 | 4.6 | 31.68 | 32.119 | 36.49117 |
| 2 | 49.5 | 5.42 | 23.575 | 14.747 | 45.576642 |
| 3 | 70 | 6.58 | 17.15 | 2.466 | 58.422527 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 240.681 | 1.8 | 1.8061 / 40.95 | element 1 |
| 2 | 21.536 | 6.92 | air | asphere |
| 3 | 31.216 | 3.92 | 1.80518 / 25.43 | element 2 |
| 4 | 65.55 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 15.092 | 6.07 | 1.58313 / 59.36 | element 3, asphere |
| 7 | -24.326 | 1.5 | 1.74077 / 27.79 | element 4 |
| 8 | -168.628 | 5.68 | air |  |
| 9 | -53.269 | 1.8 | 1.72916 / 54.68 | element 5 |
| 10 | -120.302 | 4.56 | air |  |
| 11 | -113.674 | 1.8 | 1.49241 / 57.66 | element 6, asphere |
| 12 | 88.971 | d12 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.2177 | -1.243E-06 | 2.0857E-09 | -1.9934E-11 |
| 6 | 0 | -2.2122E-06 | -7.4253E-09 | 2.4774E-10 |
| 11 | 0 | -3.7379E-04 | -3.3626E-07 | -4.7026E-09 |
| 12 | 0 | -2.6163E-04 | 5.7877E-07 | 3.5854E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 11 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.5 | mm | 0.146 | printed | lens table of Embodiment 11 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.6 | mm | 0.182 | printed | lens table of Embodiment 11 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 58.4 | mm | 0.234 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
