# Miniature camera lens, 6 elements, 3.877 mm, f/2.1

- lens: US10539761B2/table-1
- source: US10539761B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.877
- f_number: 2.1
- half_field_deg: 37.995
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.877 mm at f/2.1, with a half field of
37.995 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.076 behind surface 1, as printed in the patent.
- F-number 2.1 (focal length divided by entrance pupil diameter).
- Half field: 37.995 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0703 | 0.23 | 1.7225 / 29.23 | element 1, asphere |
| 2 | 1.5749 | 0.031 | air | asphere |
| 3 | 1.7883 | 0.533 | 1.5378 / 74.70 | element 2, asphere |
| 4 | -9.4265 | 0.692 | air | asphere |
| 5 | -5.7505 | 0.276 | 1.6713 / 19.24 | element 3, asphere |
| 6 | 1900.8978 | 0.203 | air | asphere |
| 7 | -2.5099 | 0.697 | 1.5449 / 55.93 | element 4, asphere |
| 8 | -1.7201 | 0.03 | air | asphere |
| 9 | 3.3854 | 0.601 | 1.5352 / 56.09 | element 5, asphere |
| 10 | -9.6483 | 0.72 | air | asphere |
| 11 | -1.8521 | 0.23 | 1.5352 / 56.09 | element 6, asphere |
| 12 | 4.2636 | 0.168 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.9003 | -5.8999E-02 | -3.143E-02 | 1.602E-02 | -1.1567E-01 | 2.3219E-01 | -2.1036E-01 | 7.3843E-02 |
| 2 | -3.7241 | -2.9273E-02 | 4.8567E-04 | -2.3371E-01 | 3.9025E-01 | -3.6467E-01 | 1.6576E-01 | -2.125E-02 |
| 3 | -6.22 | 1.0437E-01 | 1.411E-02 | -1.1809E-01 | 1.7882E-01 | -6.8574E-02 | -1.7141E-02 | 8.0462E-03 |
| 4 | -80.482 | -2.7777E-02 | 1.0867E-02 | 1.2611E-01 | -1.9528E-01 | 3.1151E-01 | -2.5265E-01 | 5.9422E-02 |
| 5 | 28.569 | -1.8903E-01 | -5.2572E-03 | 8.2253E-02 | -3.416E-02 | -1.9908E-02 | 3.4775E-02 | -2.6916E-02 |
| 6 | -98.987 | -1.5284E-01 | 1.2424E-02 | 1.8674E-02 | 2.6574E-03 | 6.5552E-05 | -5.4176E-03 | 1.2111E-03 |
| 7 | 2.6368 | 7.8053E-02 | -6.5406E-02 | 1.3476E-02 | 8.0918E-03 | -1.4672E-03 | -2.8165E-03 | 1.9829E-03 |
| 8 | -3.7758 | -8.5709E-02 | 1.9965E-02 | -5.4657E-03 | -2.0732E-03 | -5.4092E-04 | 9.7202E-05 | 2.2667E-04 |
| 9 | 2.1048 | -4.7688E-02 | 3.7607E-03 | -2.8383E-03 | -7.0357E-04 | 1.2154E-04 | 5.5842E-05 | -1.1057E-05 |
| 10 | 21.432 | 9.1185E-03 | -9.9174E-03 | 2.5935E-04 | 2.1746E-04 | 3.1532E-05 | 3.288E-06 | 1.7016E-07 |
| 11 | -1.2646 | -3.7897E-02 | 9.8205E-03 | 1.1543E-03 | -1.0727E-04 | -3.142E-05 | -3.191E-06 | 8.1264E-07 |
| 12 | -8.8409 | -5.2957E-02 | 1.4871E-02 | -1.6778E-03 | -2.4034E-05 | 1.0564E-05 | 8.9794E-07 | -1.3578E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.877 | mm | 0.0155 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.995 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
