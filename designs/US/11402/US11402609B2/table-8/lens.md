# Wide-angle lens, 4 elements, 2.41 mm, f/1.45

- lens: US11402609B2/table-8
- source: US11402609B2
- example: Table 8, TABLE-US-00008 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.41
- f_number: 1.45
- half_field_deg: 71.35
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by TAMRON CO., LTD. from the patent "Optical system and imaging apparatus". It has
4 elements and 6 aspheric surfaces. The focal length is 2.41 mm at f/1.45, with a half field of
71.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 1.45 (focal length divided by entrance pupil diameter).
- Half field: 71.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.469 | 0.8 | 1.9109 / 35.20 | element 1 |
| 2 | 5.295 | 2.6887 | air |  |
| 3 | 17.500 | 0.9756 | 1.5350 / 55.63 | element 2, asphere |
| 4 | 4.389 | 7.9059 | air | asphere |
| 5 | infinity | 0.7189 | air | stop |
| 6 | 8.442 | 2.5904 | 1.5350 / 55.63 | element 3, asphere |
| 7 | -16.684 | 2.0205 | air | asphere |
| 8 | 9.468 | 2.5 | 1.5350 / 55.63 | element 4, asphere |
| 9 | -10.381 | 2.5 | air | asphere |
| 10 | infinity | 0.3 | 1.5163 / 64.15 | filter or cover glass |
| 11 | infinity | 2 | air |  |
| 12 | infinity | 0.5 | 1.5163 / 64.15 | filter or cover glass |
| 13 | infinity | 1.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -7.69079E-01 | 2.70705E-03 | -1.60653E-04 | 5.37853E-06 | -8.15435E-08 |
| 4 | -1.71633E+00 | 6.40322E-03 | -1.66872E-04 | 8.18927E-06 | -8.16843E-09 |
| 6 | -8.39844E-01 | -1.85333E-04 | 8.59034E-06 | -5.56907E-08 | 0 |
| 7 | 7.31789E+00 | -4.46747E-04 | 3.81024E-05 | -3.80322E-07 | 0 |
| 8 | -3.70256E+00 | -7.59605E-04 | 4.68472E-06 | 3.51524E-07 | -4.72965E-09 |
| 9 | 1.20079E+00 | 6.28101E-04 | -1.38486E-05 | 7.14766E-07 | 5.23355E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.41 | mm | 0.951 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The columns B, C, D and E of the aspheric table are the terms r^4, r^6, r^8 and r^10, as in the
  other examples of the patent. The lens is made for 850 nm; at the d line the best focus lies about
  0.1 mm away from the printed image plane.
