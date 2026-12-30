# Zoom lens, 12 elements, 18.55 to 53.4 mm

- lens: US8385002B2/embodiment-2
- source: US8385002B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.55 to 53.4
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and photographing
apparatus". It has 12 elements and one aspheric surface. The focal length is 18.55 to 53.4 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | d3 | d9 | d11 | d18 | d22 |
|---|---|---|---|---|---|---|
| 1 | 18.55 | 0.850 | 15.365 | 4.147 | 4.519 | 20.764 |
| 2 | 28.0 | 9.422 | 9.027 | 4.555 | 3.284 | 28.285 |
| 3 | 53.4 | 23.523 | 2.340 | 5.816 | 1.894 | 42.896 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.724 | 2 | 1.80518 / 25.46 | element 1 |
| 2 | 34.435 | 6.3 | 1.6968 / 55.46 | element 2 |
| 3 | 328.432 | d3 | air |  |
| 4 | 78.396 | 1.2 | 1.713 / 53.94 | element 3 |
| 5 | 10.961 | 7.59 | air |  |
| 6 | -46.07 | 1.34 | 1.6968 / 55.46 | element 4 |
| 7 | 29.175 | 0.12 | air |  |
| 8 | 19.296 | 4.15 | 1.80518 / 25.46 | element 5 |
| 9 | 75.176 | d9 | air |  |
| 10 | 50.691 | 1.86 | 1.6516 / 58.4 | element 6 |
| 11 | -41.933 | d11 | air |  |
| 12 | infinity | 0.1 | air | stop |
| 13 | 12.516 | 3.39 | 1.48749 / 70.44 | element 7 |
| 14 | -43.926 | 0.6 | 1.84666 / 23.78 | element 8 |
| 15 | 61.068 | 3.76 | air |  |
| 16 | -196.434 | 1.8 | 1.70154 / 41.15 | element 9 |
| 17 | -18.007 | 0.55 | 1.6516 / 58.4 | element 10 |
| 18 | 45.182 | d18 | air |  |
| 19 | 28.582 | 3.3 | 1.58313 / 59.46 | element 11 |
| 20 | -28.733 | 1.73 | air | asphere |
| 21 | -25.04 | 2.07 | 1.80611 / 40.73 | element 12 |
| 22 | -119.822 | d22 | air |  |
| 23 | infinity | 2.24 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 20 | -1 | 8.5985E-05 | 3.95336E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.55 | mm | 0.0742 | printed | tables of embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.10 | mm | 0.02 | printed | tables of embodiment 2 in text.md |
| f_2 | focal length | position 2 | 28.0 | mm | 0.112 | printed | tables of embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.10 | mm | 0.02 | printed | tables of embodiment 2 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | tables of embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.10 | mm | 0.0256 | printed | tables of embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
