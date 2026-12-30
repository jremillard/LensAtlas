# Camera lens, 7 elements, 2.899 mm, f/1.83

- lens: US12105265B2/table-1
- source: US12105265B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.899
- f_number: 1.83
- half_field_deg: 97.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Nanning) Co., Ltd. from the patent "Camera optical lens". It has 7
elements and 4 aspheric surfaces. The focal length is 2.899 mm at f/1.83, with a half field of 97.45
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number 1.83 (focal length divided by entrance pupil diameter).
- Half field: 97.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.14014 | 1.218 | 1.6510 / 56.24 | element 1 |
| 2 | 8.89087 | 5.659 | air |  |
| 3 | -10.00610 | 1.358 | 1.5831 / 59.37 | element 2, asphere |
| 4 | -14.15104 | 0.609 | air | asphere |
| 5 | -31.25937 | 0.629 | 1.6180 / 63.32 | element 3 |
| 6 | 4.37867 | 1.269 | air |  |
| 7 | 17.92240 | 5.499 | 1.8081 / 22.76 | element 4 |
| 8 | -11.05510 | 1.014 | air |  |
| 9 | infinity | 0.748 | air | stop |
| 10 | 11.77016 | 1.45 | 1.9591 / 17.47 | element 5 |
| 11 | 4.99876 | 4.977 | 1.5952 / 67.74 | element 6 |
| 12 | -6.05390 | 0.199 | air |  |
| 13 | 5.62000 | 3.17 | 1.5831 / 59.37 | element 7, asphere |
| 14 | 6.67583 | 1.702 | air | asphere |
| 15 | infinity | 0.4 | 1.5168 / 64.20 | filter or cover glass |
| 16 | infinity | 1.056 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.20 | filter or cover glass |
| 18 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.7141842E-03 | -1.4200034E-05 | 7.4274515E-08 | 0 |
| 4 | 0 | 2.1344431E-03 | -1.0922261E-05 | 8.6787095E-07 | 5.7317018E-09 |
| 13 | 0.048210538 | -8.027797E-04 | 2.858659E-06 | 9.3417374E-08 | -6.1986286E-09 |
| 14 | 0.41523018 | -4.8611796E-04 | -1.19598E-06 | 5.0440347E-07 | 9.9641583E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.899 | mm | 0.0116 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, none, 9, 10, 11, 12, 13, 14, 15, 16, 17.
