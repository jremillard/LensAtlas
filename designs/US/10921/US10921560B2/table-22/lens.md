# Wide-angle lens, 5 elements, 3.01 mm

- lens: US10921560B2/table-22
- source: US10921560B2
- example: Table 22, TABLE-US-00022 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.01
- half_field_deg: 45.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.01 mm, with a half
field of 45.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1522 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 45.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4040 | 0.4343 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.5658 | 0.3748 | air | asphere |
| 3 | -5.6609 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | 13.2106 | 0.0453 | air | asphere |
| 5 | 13.1321 | 0.7111 | 1.55 / 56.1 | element 3, asphere |
| 6 | -2.5894 | 0.1899 | air | asphere |
| 7 | -4.5735 | 0.4722 | 1.55 / 56.1 | element 4, asphere |
| 8 | -0.9578 | 0.3683 | air | asphere |
| 9 | -1.8140 | 0.3609 | 1.55 / 56.1 | element 5, asphere |
| 10 | 1.3910 | 0.3888 | air | asphere |
| 11 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.3543 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.5058 | -3.3545E-02 | 6.6529E-01 | -6.5404E+00 | 3.8721E+01 | -1.43E+02 | 3.3217E+02 | -4.7224E+02 | 3.7555E+02 | -1.2842E+02 |
| 2 | -67.3095 | 1.9803E-01 | -5.1344E-01 | 1.0177E+00 | 1.2197E+00 | -2.3197E+01 | 8.9325E+01 | -1.7295E+02 | 1.6845E+02 | -6.6191E+01 |
| 3 | 37.0012 | -2.0563E-01 | -1.7914E-01 | -1.1521E+00 | 2.1717E+01 | -1.3871E+02 | 4.5258E+02 | -8.2632E+02 | 7.9994E+02 | -3.2274E+02 |
| 4 | -98.8285 | 5.7313E-02 | -2.4396E+00 | 1.2964E+01 | -4.0159E+01 | 7.8451E+01 | -9.6254E+01 | 7.1626E+01 | -2.9507E+01 | 5.1923E+00 |
| 5 | 14.7131 | 1.9586E-01 | -2.6403E+00 | 1.1828E+01 | -3.2167E+01 | 5.6115E+01 | -6.2101E+01 | 4.2085E+01 | -1.5941E+01 | 2.5874E+00 |
| 6 | 0.6293 | 5.4494E-02 | -5.2604E-01 | 1.8217E-01 | 9.832E-01 | -1.643E+00 | 1.0519E+00 | -2.4146E-01 | 0 | 0 |
| 7 | 9.3619 | 1.6378E-01 | -2.4127E-01 | -1.0351E+00 | 2.9261E+00 | -3.1476E+00 | 1.7749E+00 | -5.2869E-01 | 6.7257E-02 | -5.1452E-04 |
| 8 | -3.9063 | 8.0324E-03 | 1.2328E-01 | -7.727E-01 | 1.3664E+00 | -1.1141E+00 | 4.9791E-01 | -1.2718E-01 | 1.758E-02 | -1.029E-03 |
| 9 | -0.0701 | 2.4903E-01 | -9.6102E-01 | 1.7356E+00 | -1.8135E+00 | 1.1681E+00 | -4.6467E-01 | 1.1132E-01 | -1.4769E-02 | 8.3754E-04 |
| 10 | -2.5407 | -2.9569E-01 | 2.681E-01 | -1.6853E-01 | 7.3235E-02 | -2.2284E-02 | 4.6829E-03 | -6.4647E-04 | 5.2442E-05 | -1.8807E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.01 | mm | 0.0398 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 3.014 mm and the rays meet; with the printed ones it is
  2.977 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
