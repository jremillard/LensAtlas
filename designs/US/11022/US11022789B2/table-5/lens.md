# Camera lens, 7 elements, 2.245 mm, f/2.06

- lens: US11022789B2/table-5
- source: US11022789B2
- example: Table 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.245
- f_number: 2.06
- half_field_deg: 87
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by TAMRON CO., LTD. from the patent "Observation imaging apparatus". It has 7 elements
and 4 aspheric surfaces. The focal length is 2.245 mm at f/2.06, with a half field of 87 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.06 (focal length divided by entrance pupil diameter).
- Half field: 87 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.706 | 1 | 1.9537 / 32.32 | element 1 |
| 2 | 4.850 | 2.727 | air |  |
| 3 | 415.404 | 0.5 | 1.5688 / 56.04 | element 2 |
| 4 | 2.456 | 2.832 | air |  |
| 5 | 7.536 | 1.218 | 1.9537 / 32.32 | element 3 |
| 6 | 275.631 | 0.5 | air |  |
| 7 | infinity | 0.7 | air | stop |
| 8 | -15.181 | 1.272 | 1.8830 / 40.81 | element 4 |
| 9 | -4.955 | 0.3 | air |  |
| 10 | 7.850 | 1.821 | 1.5533 / 71.68 | element 5, asphere |
| 11 | -8.471 | 0.413 | air | asphere |
| 12 | -7.415 | 0.3 | 2.0027 / 19.31 | element 6 |
| 13 | 7.008 | 0.3 | air |  |
| 14 | 4.093 | 2.749 | 1.5533 / 71.68 | element 7, asphere |
| 15 | -5.025 | 1.668 | air | asphere |
| 16 | infinity | 0.7 | 1.5168 / 64.20 | filter or cover glass |
| 17 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | -8.6873 | -3.4428E-03 | 5.1418E-06 | -7.7574E-04 | 2.1516E-04 | -3.1262E-05 |
| 11 | 5.4719 | -8.0609E-03 | 3.2449E-05 | -2.9764E-04 | 5.7982E-05 | -5.3481E-06 |
| 14 | -7.6567 | 6.1786E-03 | -8.8641E-04 | 1.0347E-04 | -7.7893E-06 | 2.2764E-07 |
| 15 | -7.0835 | -2.4097E-03 | 5.3792E-04 | -1.4962E-05 | -2.6757E-06 | 1.0881E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.245 | mm | 0.00898 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Table 7 prints for example 3 the F-number 2.060, the half angle of view 87.000 degrees, an image
  diagonal YY of 11.000 and an object distance L of 200.
