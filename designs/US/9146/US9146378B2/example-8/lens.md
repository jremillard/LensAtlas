# Wide-angle lens, 3 elements, 0.89 mm, f/2.2

- lens: US9146378B2/example-8
- source: US9146378B2
- example: Example 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.89
- f_number: 2.2
- half_field_deg: 45.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens assembly,
image capturing device and mobile terminal". It has 3 elements and 6 aspheric surfaces. The focal
length is 0.89 mm at f/2.2, with a half field of 45.9 degrees.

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
- Half field: 45.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.469 | 0.247 | 1.603 / 38.0 | element 1, asphere |
| 2 | -1.912 | -0.004 | air | asphere |
| 3 | infinity | 0.228 | air | stop |
| 4 | -0.408 | 0.195 | 1.586 / 55.0 | element 2, asphere |
| 5 | -0.353 | 0.025 | air | asphere |
| 6 | 0.469 | 0.2 | 1.586 / 55.0 | element 3, asphere |
| 7 | 0.388 | 0.22 | air | asphere |
| 8 | infinity | 0.145 | 1.517 / 64.2 | filter or cover glass |
| 9 | infinity | 0.198 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.2224 | -1.3055E+00 | 5.5074E-01 | -2.8141E+01 | 0 | 0 | 0 | 0 |
| 2 | -20.696 | -1.742E+00 | -7.156E-01 | 2.8621E+01 | 0 | 0 | 0 | 0 |
| 4 | -6.9503 | -4.7868E+00 | 2.1451E+01 | -7.9739E+02 | 1.9005E+04 | -9.456E+04 | 0 | 0 |
| 5 | -7.6226 | -1.2148E+01 | 1.2627E+02 | -1.2443E+03 | 9.1595E+03 | -2.299E+04 | 0 | 0 |
| 6 | -0.99558 | -5.6843E+00 | 2.153E+01 | -5.3532E+01 | 8.3998E+01 | -7.0743E+01 | 2.0601E+01 | 2.3995E+00 |
| 7 | -3.9951 | -1.6872E+00 | 4.3809E+00 | -7.3765E+00 | 4.6844E+00 | 3.4379E+00 | -2.5197E+00 | -2.6819E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.89 | mm | 0.00994 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
