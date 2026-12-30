# Zoom lens, 9 elements, 18.50 to 53.30 mm, f/3.5 to 5.8

- lens: US7253966B2/table-2
- source: US7253966B2
- example: Table 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 18.50 to 53.30
- f_number: 3.5 to 5.8
- half_field_deg: 38.7 to 15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 9 elements and one
aspheric surface. The focal length is 18.50 to 53.30 mm at f/3.5 to 5.8, with a half field of 38.7
to 15 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d19 |
|---|---|---|---|---|---|
| 1 | 18.50 | 3.5 | 38.7 | 38.83 | 37.652297 |
| 2 | 53.30 | 5.8 | 15 | 2 | 74.387632 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 444.292 | 3.06 | 1.69895 / 30.1 | element 1 |
| 2 | -444.292 | 0.1 | air |  |
| 3 | 42.708 | 1.2 | 1.804 / 46.6 | element 2 |
| 4 | 15.736 | 8.17 | air |  |
| 5 | 3776.523 | 1 | 1.6968 / 55.5 | element 3 |
| 6 | 22.22 | 1.84 | air |  |
| 7 | 31.745 | 5.22 | 1.6668 / 33 | element 4 |
| 8 | -140.405 | 0.2 | air |  |
| 9 | 64.463 | 1.9 | 1.52538 / 56.3 | element 5 |
| 10 | 62.546 | d10 | air | asphere |
| 11 | infinity | 0.6 | air | stop |
| 12 | 54.135 | 2.49 | 1.58913 / 61.2 | element 6 |
| 13 | -87.008 | 0.1 | air |  |
| 14 | 18.098 | 3.4 | 1.51633 / 64.1 | element 7 |
| 15 | 304.893 | 3.19 | air |  |
| 16 | -48.503 | 5.9 | 1.6727 / 32.1 | element 8 |
| 17 | 17.164 | 1.15 | air |  |
| 18 | 37.978 | 5.3 | 1.51742 / 52.4 | element 9 |
| 19 | -22.94 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -2.0822e-05 | 1.9203e-08 | -9.4078e-10 | 5.60152e-12 | -1.3718e-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.50 | mm | 0.074 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 53.30 | mm | 0.213 | printed | lens table of Table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.63 | mm | 0.151 | printed | lens table of Table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 74.34 | mm | 0.297 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent gives the stop only in words, 0.6 in front of its surface 11. It is surface 11 here, so
  the later surfaces have a number that is higher by one than in the patent.
