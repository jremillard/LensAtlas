# Miniature camera lens, 6 elements, 1.2 mm, f/2.1

- lens: US10901185B2/table-4
- source: US10901185B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.2
- f_number: 2.1
- half_field_deg: 89.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging
system". It has 6 elements and 10 aspheric surfaces. The focal length is 1.2 mm at f/2.1, with a
half field of 89.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.1 (focal length divided by entrance pupil diameter).
- Half field: 89.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.5914 | 0.7971 | 1.59 / 58.3 | element 1 |
| 2 | 0.8581 | 0.7026 | air |  |
| 3 | -7.7660 | 1 | 1.67 / 20.4 | element 2, asphere |
| 4 | -4.1619 | 0.1568 | air | asphere |
| 5 | infinity | 0.1631 | air | stop |
| 6 | 1.2223 | 0.5373 | 1.55 / 56.1 | element 3, asphere |
| 7 | -1.3760 | 0.054 | air | asphere |
| 8 | -3.5286 | 0.22 | 1.65 / 23.5 | element 4, asphere |
| 9 | 1.2403 | 0.0476 | air | asphere |
| 10 | 1.6068 | 0.479 | 1.55 / 56.1 | element 5, asphere |
| 11 | -4.5894 | 0.1609 | air | asphere |
| 12 | 1.6081 | 0.455 | 1.54 / 55.9 | element 6, asphere |
| 13 | 1.5846 | 0.2035 | air | asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.913 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 80.5955 | -1.2162E-01 | 1.8849E-01 | -1.5211E+00 | 7.5199E+00 | -2.2215E+01 | 4.0669E+01 | -4.3886E+01 | 2.5016E+01 | -5.3709E+00 |
| 4 | -76.1056 | -3.4969E-01 | 5.4336E-01 | -3.2627E+00 | 6.2363E+01 | -6.09E+02 | 3.2671E+03 | -9.9395E+03 | 1.614E+04 | -1.0884E+04 |
| 6 | -0.7406 | -2.0378E-01 | 3.2852E-02 | 1.0041E+00 | -6.4533E+00 | 2.005E+01 | -2.039E+01 | -3.8759E+01 | 1.1667E+02 | -7.7554E+01 |
| 7 | -0.0324 | 1.1024E+00 | -1.5869E+01 | 1.1787E+02 | -5.8169E+02 | 1.9839E+03 | -4.5826E+03 | 6.8212E+03 | -5.9036E+03 | 2.2676E+03 |
| 8 | 3.0038 | 1.2959E+00 | -2.1182E+01 | 1.6181E+02 | -8.2867E+02 | 2.9733E+03 | -7.2782E+03 | 1.1485E+04 | -1.0493E+04 | 4.214E+03 |
| 9 | -1.8769 | 4.8189E-01 | -9.862E+00 | 7.7021E+01 | -3.6649E+02 | 1.138E+03 | -2.3034E+03 | 2.9207E+03 | -2.1028E+03 | 6.5468E+02 |
| 10 | -0.4481 | -1.9894E-03 | -2.77E+00 | 2.587E+01 | -1.2059E+02 | 3.3379E+02 | -5.6423E+02 | 5.634E+02 | -2.9658E+02 | 5.8853E+01 |
| 11 | 23.5167 | -1.9917E-01 | 6.8777E-01 | 6.5421E-01 | -8.166E+00 | 2.9627E+01 | -6.788E+01 | 9.9202E+01 | -8.0247E+01 | 2.6532E+01 |
| 12 | 1.6705 | -4.6199E-01 | 3.7327E-01 | -2.028E-01 | -1.5536E+00 | 5.0672E+00 | -9.0639E+00 | 9.4133E+00 | -5.0115E+00 | 8.6763E-01 |
| 13 | 0.2458 | -1.9763E-01 | -2.8461E-01 | 1.3506E+00 | -3.4902E+00 | 5.841E+00 | -6.5492E+00 | 4.735E+00 | -1.9827E+00 | 3.6236E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2 | mm | 0.0172 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 1.202 mm
  and the rays meet; with the printed ones it is 1.188 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
