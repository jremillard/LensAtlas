# Miniature camera lens, 3 elements, 1.16 mm, f/2.4

- lens: US9146378B2/example-6
- source: US9146378B2
- example: Example 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.16
- f_number: 2.4
- half_field_deg: 40.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and mobile terminal". It has 3 elements and 6 aspheric surfaces.
The focal length is 1.16 mm at f/2.4, with a half field of 40.7 degrees.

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
- Half field: 40.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.371 | 0.313 | 1.544 / 55.9 | element 1, asphere |
| 2 | -1.589 | -0.015 | air | asphere |
| 3 | infinity | 0.297 | air | stop |
| 4 | -0.292 | 0.189 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.298 | 0.025 | air | asphere |
| 6 | 0.655 | 0.239 | 1.544 / 55.9 | element 3, asphere |
| 7 | 0.490 | 0.25 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.2 | filter or cover glass |
| 9 | infinity | 0.267 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -3.5816 | -9.3307E-01 | 2.2485E-01 | -2.1919E+01 | 0 | 0 | 0 |
| 2 | -89.231 | -3.367E+00 | -2.7292E-02 | 1.4295E+02 | 0 | 0 | 0 |
| 4 | -2.5357 | -5.9941E+00 | -1.1447E+01 | -4.1117E+02 | 1.8241E+04 | -9.456E+04 | 0 |
| 5 | -3.6715 | -1.0995E+01 | 1.0433E+02 | -1.1556E+03 | 9.0166E+03 | -2.299E+04 | 0 |
| 6 | -2.1994 | -3.7022E+00 | 1.8609E+01 | -5.5221E+01 | 9.1726E+01 | -7.8819E+01 | 2.7336E+01 |
| 7 | -7.2018 | -1.2793E+00 | 3.6037E+00 | -5.4395E+00 | 1.5935E+00 | 3.2563E+00 | -2.2184E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.16 | mm | 0.00719 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
