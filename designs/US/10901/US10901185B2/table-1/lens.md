# Miniature camera lens, 6 elements, 1.13 mm, f/2.1

- lens: US10901185B2/table-1
- source: US10901185B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.13
- f_number: 2.1
- half_field_deg: 89.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging
system". It has 6 elements and 10 aspheric surfaces. The focal length is 1.13 mm at f/2.1, with a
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
- Image: surface 16, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.5914 | 0.45 | 1.59 / 58.3 | element 1 |
| 2 | 0.8209 | 0.5326 | air |  |
| 3 | -7.8417 | 0.8717 | 1.67 / 20.4 | element 2, asphere |
| 4 | -3.1689 | 0.1751 | air | asphere |
| 5 | infinity | 0.03 | air | stop |
| 6 | 1.1395 | 0.5628 | 1.55 / 56.1 | element 3, asphere |
| 7 | -1.0353 | 0.03 | air | asphere |
| 8 | -2.3335 | 0.22 | 1.65 / 23.5 | element 4, asphere |
| 9 | 1.1473 | 0.0713 | air | asphere |
| 10 | 1.7261 | 0.4709 | 1.55 / 56.1 | element 5, asphere |
| 11 | -5.7250 | 0.3356 | air | asphere |
| 12 | 0.6996 | 0.2709 | 1.54 / 55.9 | element 6, asphere |
| 13 | 0.7335 | 0.5697 | air | asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.271598 | air |  |
| 16 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -93.0722 | -1.7553E-01 | 1.3183E-01 | -1.5464E+00 | 1.1707E+01 | -5.1788E+01 | 1.4358E+02 | -2.45E+02 | 2.3585E+02 | -9.792E+01 |
| 4 | -1.5309 | -3.1499E-01 | 3.4848E-01 | 5.5349E+00 | -4.8811E+01 | 1.7812E+02 | -2.0732E+01 | -2.1502E+03 | 7.0216E+03 | -7.4311E+03 |
| 6 | -1.6848 | -2.6728E-01 | 1.0314E+00 | -5.8917E+00 | 5.7324E+01 | -4.522E+02 | 2.2966E+03 | -6.9708E+03 | 1.1466E+04 | -7.8298E+03 |
| 7 | -1.5284 | -3.3988E-02 | -2.041E-01 | -9.0532E+00 | 1.6861E+02 | -1.2779E+03 | 5.4214E+03 | -1.3488E+04 | 1.836E+04 | -1.052E+04 |
| 8 | 4.3017 | -4.2177E-01 | 3.3253E+00 | -4.5561E+01 | 4.5464E+02 | -2.7433E+03 | 1.022E+04 | -2.3267E+04 | 2.9723E+04 | -1.6279E+04 |
| 9 | -2.6867 | -8.982E-01 | 8.2369E+00 | -5.9849E+01 | 3.1949E+02 | -1.1649E+03 | 2.8198E+03 | -4.3439E+03 | 3.8527E+03 | -1.4944E+03 |
| 10 | -4.7025 | -8.9636E-01 | 7.3677E+00 | -4.4222E+01 | 1.9499E+02 | -5.9649E+02 | 1.2511E+03 | -1.7183E+03 | 1.3826E+03 | -4.9125E+02 |
| 11 | 43.4215 | -9.1872E-01 | 3.4563E+00 | -6.6826E+00 | -5.9963E+00 | 9.2279E+01 | -2.9552E+02 | 4.8786E+02 | -4.1815E+02 | 1.4573E+02 |
| 12 | -3.4864 | -2.0497E-01 | -4.7345E-01 | 1.5047E+00 | -2.2506E+00 | 2.3143E+00 | -1.8114E+00 | 1.0024E+00 | -3.0411E-01 | 2.8014E-02 |
| 13 | -1.1525 | -6.5593E-01 | 1.2997E-01 | 1.1861E+00 | -2.8995E+00 | 3.9187E+00 | -3.4197E+00 | 1.8808E+00 | -5.8525E-01 | 7.7585E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.13 | mm | 0.0084 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.2994 for the last distance. There the rays do not meet: they come together
  0.2716 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (1.127 mm) can differ a little from the printed one.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
