# Zoom lens, 9 elements, 7.8 to 39 mm, f/2.8 to 4.7

- lens: US6853496B2/table-1
- source: US6853496B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 7.8 to 39
- f_number: 2.8 to 4.7
- half_field_deg: 32.3 to 6.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 7.8 to 39 mm at f/2.8 to 4.7, with a half field of 32.3 to
6.7 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 9, at the distance s9 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | s9 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.8 | 2.8 | 32.3 | 0.4 | 21.21 | 20.24 | 8.58 | 1.91 |
| 2 | 11.7 | 3.2 | 21.4 | 5.47 | 16.14 | 15.17 | 12.25 | 0.9 |
| 3 | 18 | 3.6 | 14.1 | 11.09 | 10.52 | 9.55 | 14.05 | 1.92 |
| 4 | 39 | 4.7 | 6.7 | 18.7 | 2.91 | 1.94 | 20.91 | 2.91 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.622 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 23.956 | 3.22 | 1.72916 / 54.7 | element 2 |
| 3 | -4022.118 | d3 | air |  |
| 4 | 30.222 | 0.8 | 1.883 / 40.8 | element 3 |
| 5 | 8.008 | 3.1 | air |  |
| 6 | -23.515 | 0.8 | 1.72916 / 54.7 | element 4 |
| 7 | 26.755 | 0.4 | air |  |
| 8 | 13.168 | 2.29 | 1.84666 / 23.8 | element 5, asphere |
| 9 | 69.028 | d9 | air |  |
| 10 | 10.325 | 2.81 | 1.58913 / 61.2 | element 6, asphere |
| 11 | -29.732 | 0.1 | air | asphere |
| 12 | 5.751 | 2.25 | 1.497 / 81.6 | element 7 |
| 13 | 9.751 | 1 | 1.84666 / 23.8 | element 8 |
| 14 | 4.583 | d14 | air |  |
| 15 | 13.656 | 2.5 | 1.6968 / 55.5 | element 9 |
| 16 | 42.538 | d16 | air |  |
| 17 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -5.6694E-05 | -7.2664E-07 | 2.7058E-09 |
| 10 | 0 | 3.3587E-05 | 4.3865E-06 | 3.1334E-07 |
| 11 | 0 | 2.6575E-04 | 5.408E-06 | 4.4132E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.8 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 11.7 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | lens table of Table 1 in text.md |
| f_4 | focal length | position 4 | 39 | mm | 0.156 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent says that the stop is 0.97 mm in front of surface 10. s9 is the space d9 less these
  0.97 mm.
