# Miniature camera lens, 3 elements, 0.98 mm, f/2.2

- lens: US9146378B2/example-7
- source: US9146378B2
- example: Example 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.98
- f_number: 2.2
- half_field_deg: 43.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and mobile terminal". It has 3 elements and 6 aspheric surfaces.
The focal length is 0.98 mm at f/2.2, with a half field of 43.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 43.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.427 | 0.265 | 1.586 / 55.0 | element 1, asphere |
| 2 | -1.800 | -0.008 | air | asphere |
| 3 | infinity | 0.256 | air | stop |
| 4 | -0.391 | 0.212 | 1.586 / 55.0 | element 2, asphere |
| 5 | -0.329 | 0.025 | air | asphere |
| 6 | 0.576 | 0.2 | 1.614 / 25.6 | element 3, asphere |
| 7 | 0.403 | 0.2 | air | asphere |
| 8 | infinity | 0.145 | 1.517 / 64.2 | filter or cover glass |
| 9 | infinity | 0.268 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.1987 | -1.2265E+00 | 2.0408E+00 | -3.6093E+01 | 0 | 0 | 0 | 0 |
| 2 | -51.392 | -2.158E+00 | -1.1633E+01 | 1.8104E+02 | 0 | 0 | 0 | 0 |
| 4 | -3.7701 | -4.7585E+00 | 1.4589E+00 | -8.0701E+02 | 1.9921E+04 | -9.456E+04 | 0 | 0 |
| 5 | -4.944 | -1.1258E+01 | 1.1334E+02 | -1.2871E+03 | 9.4669E+03 | -2.299E+04 | 0 | 0 |
| 6 | -1.0998 | -5.0724E+00 | 2.0963E+01 | -5.4591E+01 | 8.4302E+01 | -6.6919E+01 | 2.1379E+01 | -2.9673E+00 |
| 7 | -5.2427 | -1.6137E+00 | 4.3583E+00 | -7.5428E+00 | 4.4368E+00 | 4.093E+00 | -3.2659E+00 | -1.6683E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.98 | mm | 0.00665 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
