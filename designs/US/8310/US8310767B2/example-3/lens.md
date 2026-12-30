# Miniature camera lens, 6 elements, 4.69 mm, f/2.6

- lens: US8310767B2/example-3
- source: US8310767B2
- example: Example 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.69
- f_number: 2.6
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largen Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.69 mm at f/2.6, with a
half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.6 (focal length divided by entrance pupil diameter).
- Half field: 31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.272 | air | stop |
| 2 | 1.710713 | 0.657 | 1.544 / 55.9 | element 1, asphere |
| 3 | 18.227625 | 0.14 | air | asphere |
| 4 | 18.361597 | 0.284 | 1.650 / 21.4 | element 2, asphere |
| 5 | 3.058182 | 0.08 | air | asphere |
| 6 | 5.593658 | 0.382 | 1.544 / 55.9 | element 3, asphere |
| 7 | 10.362361 | 0.493 | air | asphere |
| 8 | 106.739580 | 0.321 | 1.544 / 55.9 | element 4, asphere |
| 9 | 32.173517 | 0.167 | air | asphere |
| 10 | -2.901217 | 0.963 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.027778 | 0.35 | air | asphere |
| 12 | -4.551703 | 0.474 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.694920 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.335 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -8.32789 | 2.21182E-01 | -1.85681E-01 | 2.35598E-01 | -1.74705E-01 | 7.24179E-02 | 3.32492E-03 |
| 3 | -1 | 3.72194E-02 | 3.94423E-02 | -1.02993E-01 | 2.54376E-01 | -2.66069E-01 | 1.44916E-01 |
| 4 | 0 | -3.08691E-02 | -6.39627E-02 | 3.20677E-01 | -9.10919E-01 | 1.20563E+00 | -6.11205E-01 |
| 5 | 7.24331 | -6.21778E-02 | -9.1435E-03 | 1.16248E-01 | -3.41291E-01 | 4.12557E-01 | -2.18791E-01 |
| 6 | 1.17785 | 3.13199E-02 | 3.26528E-02 | 3.8547E-02 | -2.99492E-02 | -3.77136E-03 | 0 |
| 7 | -33.8505 | 6.15749E-03 | 1.03855E-02 | -1.34614E-03 | 7.35448E-03 | -4.48894E-03 | 0 |
| 8 | 0 | -1.2579E-01 | -2.05072E-01 | 3.46984E-01 | -4.26194E-01 | 1.75683E-01 | 0 |
| 9 | 0 | -6.55916E-02 | -1.49092E-01 | 1.20463E-01 | -6.00204E-02 | 1.87753E-02 | 0 |
| 10 | 3.66546 | 2.89743E-02 | 2.2472E-02 | -2.13283E-01 | 3.14078E-01 | -1.68254E-01 | 3.23478E-02 |
| 11 | -3.64247 | -1.33698E-01 | 1.19969E-01 | -1.15776E-01 | 6.73953E-02 | -1.73701E-02 | 1.53474E-03 |
| 12 | -2.85962 | -1.53453E-02 | -2.95018E-02 | 1.22222E-02 | -7.59983E-04 | -2.03856E-04 | 2.38432E-05 |
| 13 | -10.8704 | -5.6275E-02 | 1.6051E-02 | -6.13849E-03 | 1.53415E-03 | -2.03677E-04 | 1.10959E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.69 | mm | 0.0188 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
