# Wide-angle lens, 6 elements, 2.11 mm, f/2.4

- lens: US11719912B2/table-11
- source: US11719912B2
- example: Table 11, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.11
- f_number: 2.4
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system". It
has 6 elements and 12 aspheric surfaces. The focal length is 2.11 mm, with a half field of 65
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.9458 | 0.7826 | 1.54 / 55.9 | element 1, asphere |
| 2 | 1.3753 | 1.1685 | air | asphere |
| 3 | 5.5592 | 0.9895 | 1.65 / 23.5 | element 2, asphere |
| 4 | -30.4683 | 0.3951 | air | asphere |
| 5 | infinity | -0.0405 | air | stop |
| 6 | 3.2198 | 0.8266 | 1.55 / 56.1 | element 3, asphere |
| 7 | -2.3176 | 0.1614 | air | asphere |
| 8 | -5.7258 | 0.39 | 1.67 / 19.2 | element 4, asphere |
| 9 | 4.3035 | 0.1314 | air | asphere |
| 10 | 2.6581 | 0.9885 | 1.55 / 56.1 | element 5, asphere |
| 11 | -3.7067 | 0.605 | air | asphere |
| 12 | 2.4056 | 0.5984 | 1.54 / 55.9 | element 6, asphere |
| 13 | 1.2899 | 0.3249 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.5451 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 3.8148 | 2.791E-02 | -6.9558E-03 | 6.9319E-04 | -2.6318E-05 | 0 | 0 |
| 2 | -0.4096 | 6.2829E-02 | 8.6034E-03 | -7.1324E-03 | -3.7048E-03 | 8.6852E-04 | 0 |
| 3 | 6.0059 | -1.7696E-02 | 1.1461E-03 | -1.3451E-02 | 7.2493E-03 | -1.039E-03 | 0 |
| 4 | 80 | 1.164E-02 | -1.8732E-02 | 2.2484E-02 | -4.2434E-03 | 6.9669E-04 | 0 |
| 6 | -1.6414 | 8.0095E-03 | 1.039E-02 | -1.1303E-01 | 0 | 0 | 0 |
| 7 | 0.144 | -1.1718E-01 | 2.9214E-02 | -8.7733E-02 | 4.4374E-02 | -3.6616E-02 | 0 |
| 8 | 8.4358 | -2.3118E-01 | 1.665E-01 | -1.7217E-01 | 5.9374E-02 | 2.8929E-02 | 0 |
| 9 | -78.0931 | -1.4082E-01 | 1.4578E-01 | -1.138E-01 | 6.0635E-02 | -1.1381E-02 | 0 |
| 10 | -24.9618 | -1.1808E-02 | 8.4195E-04 | 8.5251E-04 | -3.0533E-03 | 9.7618E-04 | 0 |
| 11 | 2.7631 | -4.7157E-02 | 6.5693E-02 | -5.3203E-02 | 2.7786E-02 | -8.4392E-03 | 1.1402E-03 |
| 12 | -15.7618 | -1.9625E-01 | 3.1719E-02 | -1.4429E-02 | 6.9034E-03 | -8.4533E-04 | 0 |
| 13 | -5.3132 | -8.114E-02 | 2.607E-02 | -6.4182E-03 | 8.3861E-04 | -4.3705E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.11 | mm | 0.0709 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 65 deg | 3.02 | mm | 0.0302 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.545 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.671 for 1.67 / 19.2 the focal length is 2.102 mm
  and the rays meet; with the printed ones it is 2.047 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
