# Miniature camera lens, 5 elements, 2.09 mm, f/2.2

- lens: US10976524B2/example-2
- source: US10976524B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.09
- f_number: 2.2
- half_field_deg: 60.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Five-piece optical lens
system with a wide field of view". It has 5 elements and 10 aspheric surfaces. The focal length is
2.09 mm at f/2.2, with a half field of 60.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 60.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | -2.965 | 0.303 | 1.54 / 55.9 | element 1, asphere |
| 3 | -21.246 | 0.653 | air | asphere |
| 4 | infinity | -0.011 | air | stop |
| 5 | 4.138 | 0.93 | 1.54 / 55.9 | element 2, asphere |
| 6 | -1.161 | 0.03 | air | asphere |
| 7 | 3.088 | 0.272 | 1.66 / 20.4 | element 3, asphere |
| 8 | 1.457 | 0.389 | air | asphere |
| 9 | -3.237 | 0.945 | 1.54 / 55.9 | element 4, asphere |
| 10 | -0.919 | 0.079 | air | asphere |
| 11 | 1.927 | 0.505 | 1.66 / 20.4 | element 5, asphere |
| 12 | 0.767 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.325 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -43.835 | 2.7566E-01 | -2.224E-01 | 1.8358E-01 | -1.1799E-01 | 5.8138E-02 | -1.9797E-02 | 2.9249E-03 |
| 3 | -96.323 | 5.6309E-01 | -1.6557E-01 | -1.4312E+00 | 6.0508E+00 | -1.0881E+01 | 1.0041E+01 | -3.7836E+00 |
| 5 | 15.555 | -5.111E-02 | 6.45E-01 | -8.5859E+00 | 4.8424E+01 | -1.4443E+02 | 2.0861E+02 | -1.1044E+02 |
| 6 | -1.0786 | 1.7522E-01 | -8.4498E-01 | 2.5421E+00 | -6.4535E+00 | 1.0499E+01 | -9.8897E+00 | 3.8626E+00 |
| 7 | -3.7668 | -6.9378E-02 | -4.8265E-01 | 2.0773E+00 | -5.2584E+00 | 7.4733E+00 | -5.6422E+00 | 1.7075E+00 |
| 8 | -1.7276 | -2.4742E-01 | 3.7827E-01 | -5.6206E-01 | 6.082E-01 | -4.3195E-01 | 1.7236E-01 | -2.9095E-02 |
| 9 | 2.8353 | 1.866E-01 | -3.2396E-01 | 5.069E-01 | -4.2056E-01 | 1.9432E-01 | -4.6125E-02 | 3.7759E-03 |
| 10 | -1.3299 | 2.0213E-01 | -3.9775E-01 | 5.1104E-01 | -4.2728E-01 | 2.3474E-01 | -7.0387E-02 | 8.4309E-03 |
| 11 | -15.51 | -1.0223E-01 | -1.8146E-01 | 2.8721E-01 | -2.0483E-01 | 7.7155E-02 | -1.4506E-02 | 1.073E-03 |
| 12 | -4.0931 | -1.6026E-01 | 8.2256E-02 | -2.6504E-02 | 4.5528E-03 | -3.0455E-04 | -1.6953E-05 | 2.675E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.09 | mm | 0.0379 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.661 for 1.66 / 20.4 the focal length is 2.089 mm and the rays meet; with the printed ones it is
  2.121 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
