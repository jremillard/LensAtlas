# Miniature camera lens, 3 elements, 1.1 mm, f/2.4

- lens: US9146378B2/example-2
- source: US9146378B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.1
- f_number: 2.4
- half_field_deg: 42.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and mobile terminal". It has 3 elements and 6 aspheric surfaces.
The focal length is 1.1 mm at f/2.4, with a half field of 42.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 42.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.850 | 0.273 | 1.535 / 55.7 | element 1, asphere |
| 2 | -0.950 | -0.014 | air | asphere |
| 3 | infinity | 0.317 | air | stop |
| 4 | -0.269 | 0.194 | 1.530 / 55.8 | element 2, asphere |
| 5 | -0.280 | 0.025 | air | asphere |
| 6 | 0.583 | 0.227 | 1.543 / 56.5 | element 3, asphere |
| 7 | 0.453 | 0.2 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.2 | filter or cover glass |
| 9 | infinity | 0.317 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -90 | -1.288E+00 | -2.333E+00 | -3.5006E+01 | 0 | 0 | 0 |
| 2 | 1.2854 | -1.7043E+00 | 4.4927E+00 | -8.5048E+00 | 0 | 0 | 0 |
| 4 | -2.2784 | -6.3308E+00 | -2.5192E+00 | -3.5717E+02 | 1.7561E+04 | -9.456E+04 | 0 |
| 5 | -3.5621 | -1.1946E+01 | 1.0824E+02 | -1.1616E+03 | 9.0021E+03 | -2.299E+04 | 0 |
| 6 | -1.6507 | -4.2389E+00 | 1.934E+01 | -5.4668E+01 | 8.9851E+01 | -8.1882E+01 | 3.0924E+01 |
| 7 | -6.6831 | -1.4062E+00 | 3.7828E+00 | -5.4794E+00 | 1.515E+00 | 3.4034E+00 | -2.8318E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.1 | mm | 0.0147 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
