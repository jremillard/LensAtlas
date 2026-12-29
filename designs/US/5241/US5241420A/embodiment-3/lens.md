# Zoom lens, 16 elements, 36.11 to 131.36 mm, f/4.6 to 5.89

- lens: US5241420A/embodiment-3
- source: US5241420A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.11 to 131.36
- f_number: 4.6 to 5.89
- half_field_deg: 30.9 to 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 16 elements and
one aspheric surface. The focal length is 36.11 to 131.36 mm at f/4.6 to 5.89, with a half field of
30.9 to 9.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36.11 | 4.6 | 30.9 | 1.95 | 17.5 | 8.659 | 5.4 | 37.337303 |
| 2 | 68.87 | not given | not given | 13.281 | 8.756 | 6.079 | 19.19 | 37.398389 |
| 3 | 131.36 | 5.89 | 9.3 | 25.438 | 1.274 | 4.713 | 27.917 | 37.330783 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.4945 | 1.94 | 1.80518 / 25.43 | element 1 |
| 2 | 50.6883 | 5.6 | 1.603 / 65.48 | element 2 |
| 3 | -250.1643 | 0.15 | air |  |
| 4 | 31.7923 | 3.9 | 1.4565 / 90.77 | element 3 |
| 5 | 55.9558 | d5 | air |  |
| 6 | 95.7177 | 1.1 | 1.834 / 37.16 | element 4 |
| 7 | 16.1708 | 4.242 | air |  |
| 8 | -163.1137 | 0.91 | 1.8061 / 40.95 | element 5 |
| 9 | 44.2051 | 0.15 | air |  |
| 10 | 25.5672 | 3.65 | 1.84666 / 23.78 | element 6 |
| 11 | -27.1032 | 0.85 | 1.7725 / 49.66 | element 7 |
| 12 | infinity | 0.933 | air |  |
| 13 | -27.5721 | 0.85 | 1.834 / 37.16 | element 8 |
| 14 | -214.7555 | d14 | air |  |
| 15 | infinity | 1.1 | air | stop |
| 16 | 33.5325 | 2.38 | 1.6516 / 58.52 | element 9 |
| 17 | -59.2365 | 0.15 | air |  |
| 18 | 37.1593 | 2.48 | 1.48749 / 70.2 | element 10 |
| 19 | -505.7675 | 0.545 | air |  |
| 20 | -35.5239 | 1.21 | 1.80518 / 25.43 | element 11 |
| 21 | -2596.5798 | d21 | air |  |
| 22 | 170.5873 | 2.36 | 1.58313 / 59.36 | element 12 |
| 23 | -38.3502 | 3.168 | air |  |
| 24 | -120.1658 | 2.47 | 1.6968 / 55.52 | element 13 |
| 25 | -29.317 | 2.186 | air |  |
| 26 | -24.7435 | 1 | 1.834 / 37.16 | element 14 |
| 27 | -68.7241 | d27 | air | asphere |
| 28 | -106.5424 | 3.2 | 1.62374 / 47.1 | element 15 |
| 29 | -60.8491 | 2.284 | air |  |
| 30 | -36.1664 | 1.43 | 1.63854 / 55.38 | element 16 |
| 31 | -60.5999 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 27 | 0 | 1.2548E-05 | 4.8371E-09 | 2.8292E-10 | -1.5268E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.11 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 68.87 | mm | 0.275 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 131.36 | mm | 0.525 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
