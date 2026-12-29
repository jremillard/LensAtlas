# Zoom lens, 11 elements, 36.2 to 77.2 mm, f/2.9 to 4.6

- lens: US5267084A/example-2
- source: US5267084A
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 77.2
- f_number: 2.9 to 4.6
- half_field_deg: 31.88 to 15.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact, fast zoom lens system". It has 11
elements and one aspheric surface. The focal length is 36.2 to 77.2 mm at f/2.9 to 4.6, with a half
field of 31.88 to 15.16 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 2.9 | 31.88 | 3.5 | 17.509 | 8.312636 |
| 2 | 52.9 | 3.49 | 21.58 | 14.032 | 9.651 | 20.05505 |
| 3 | 77.2 | 4.6 | 15.16 | 18.789 | 2.5 | 40.402996 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.5 | 1.78472 / 25.68 | element 1 |
| 2 | 67.225 | 4.1 | 1.61405 / 54.95 | element 2 |
| 3 | 237.641 | 0.2 | air |  |
| 4 | 34.228 | 4.8 | 1.6968 / 56.49 | element 3 |
| 5 | 407.736 | d5 | air |  |
| 6 | -47.492 | 1.1 | 1.72916 / 54.68 | element 4 |
| 7 | 16.774 | 1.601 | air |  |
| 8 | 24.127 | 3.5 | 1.80518 / 25.43 | element 5 |
| 9 | -95.068 | 2 | air |  |
| 10 | infinity | 2 | air | stop |
| 11 | -149.985 | 3.5 | 1.58913 / 61.68 | element 6 |
| 12 | -28.924 | 1.2 | air | asphere |
| 13 | -24.694 | 1.6 | 1.78472 / 25.68 | element 7 |
| 14 | 34.573 | 5.3 | 1.61272 / 58.75 | element 8 |
| 15 | -26.622 | 0.2 | air |  |
| 16 | -76.103 | 4 | 1.6968 / 56.49 | element 9 |
| 17 | -19.077 | d17 | air |  |
| 18 | -33.416 | 3.242 | 1.78472 / 25.68 | element 10 |
| 19 | -24.56 | 3.839 | air |  |
| 20 | -25.011 | 2.1 | 1.72916 / 54.68 | element 11 |
| 21 | 96.031 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 4.2078E-05 | 4.7849E-08 | 2.0427E-09 | -1.8664E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.31 | mm | 0.0332 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 52.9 | mm | 0.212 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.05 | mm | 0.0802 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 77.2 | mm | 0.309 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.4 | mm | 0.162 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
