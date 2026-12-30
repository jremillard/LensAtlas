# Wide-angle lens, 6 elements, 3.42 mm, f/3.2

- lens: US11899179B2/table-5
- source: US11899179B2
- example: Table 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.42
- f_number: 3.2
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.42 mm at f/3.2, with a
half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 3.2 (focal length divided by entrance pupil diameter).
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.4920 | 0.6 | 1.54 / 55.6 | element 1, asphere |
| 2 | 3.1332 | 4.9133 | air | asphere |
| 3 | 5.1628 | 1.9259 | 1.65 / 23.5 | element 2, asphere |
| 4 | 7.3838 | 2.8842 | air | asphere |
| 5 | infinity | 0.2826 | air | stop |
| 6 | 11.8330 | 2.0455 | 1.55 / 56.1 | element 3, asphere |
| 7 | -7.0764 | 0.2105 | air | asphere |
| 8 | 26.9846 | 2.6513 | 1.57 / 63.0 | element 4, asphere |
| 9 | -3.3227 | 0.05 | air | asphere |
| 10 | -5.9619 | 0.8 | 1.67 / 20.3 | element 5, asphere |
| 11 | 30.6037 | 1.3905 | air | asphere |
| 12 | 8.3264 | 1.8443 | 1.54 / 55.6 | element 6, asphere |
| 13 | 7.5645 | 0.7368 | air | asphere |
| 14 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 1.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 21.0208 | 9.048E-04 | -2.4392E-05 | 3.5001E-07 | -2.7318E-09 | 1.125E-11 | -2.0453E-14 | 9.0851E-18 |
| 2 | -2.7747 | 5.87E-03 | -3.6778E-04 | 3.3086E-05 | -1.8673E-06 | 5.7586E-08 | -9.0463E-10 | 5.6452E-12 |
| 3 | -0.7004 | -2.6456E-03 | 3.4368E-04 | -2.4306E-06 | -1.7703E-06 | 1.7221E-07 | -8.1502E-09 | 1.4308E-10 |
| 4 | 1.4391 | -1.7102E-03 | 1.0689E-03 | -1.3806E-04 | 2.0603E-05 | -2.665E-06 | 2.0907E-07 | -7.1244E-09 |
| 6 | -68.8351 | 3.0813E-03 | -1.5324E-03 | 2.9677E-05 | 6.2489E-04 | -4.7013E-04 | 1.4358E-04 | -1.7467E-05 |
| 7 | -8.8807 | -8.2429E-03 | -1.0869E-04 | -4.8391E-05 | 1.1366E-04 | -2.7339E-05 | 2.9368E-06 | -1.4138E-07 |
| 8 | -57.034 | -3.6309E-03 | 1.8744E-04 | -1.9896E-04 | 8.5442E-05 | -1.3572E-05 | 1.0117E-06 | -3.0971E-08 |
| 9 | -2.3263 | -4.2239E-03 | 1.4845E-03 | -6.5747E-04 | 1.3483E-04 | -1.642E-05 | 1.1006E-06 | -3.0616E-08 |
| 10 | -1.8507 | -3.3072E-03 | 7.7003E-05 | -3.4012E-04 | 1.0513E-04 | -1.4429E-05 | 9.0721E-07 | -2.1282E-08 |
| 11 | 37.1754 | 1.4994E-03 | -1.4297E-03 | 2.5528E-04 | -2.3517E-05 | 1.2239E-06 | -3.4143E-08 | 3.9766E-10 |
| 12 | 0.0957 | -3.8373E-04 | -1.2961E-04 | -2.1993E-06 | 6.4726E-07 | -2.6859E-08 | 4.6843E-10 | -3.1084E-12 |
| 13 | -16.9047 | 2.4084E-03 | -2.3427E-04 | 5.6641E-06 | 1.7745E-07 | -1.4691E-08 | 3.3348E-10 | -2.5928E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.42 | mm | 0.0375 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 70 deg | 6.3 | mm | 0.063 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.6,
  1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.3 the focal length is 3.425 mm and the rays meet; with
  the printed ones it is 3.451 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
