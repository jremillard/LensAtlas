# Miniature camera lens, 5 elements, 1.97 mm, f/2.4

- lens: US10976524B2/example-3
- source: US10976524B2
- example: Example 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.97
- f_number: 2.4
- half_field_deg: 62.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Five-piece optical lens
system with a wide field of view". It has 5 elements and 10 aspheric surfaces. The focal length is
1.97 mm at f/2.4, with a half field of 62.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 62.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | -2.864 | 0.326 | 1.54 / 55.9 | element 1, asphere |
| 3 | 82.550 | 0.602 | air | asphere |
| 4 | infinity | 0.006 | air | stop |
| 5 | 4.597 | 1.007 | 1.54 / 55.9 | element 2, asphere |
| 6 | -1.008 | 0.03 | air | asphere |
| 7 | 3.642 | 0.298 | 1.66 / 20.4 | element 3, asphere |
| 8 | 1.444 | 0.394 | air | asphere |
| 9 | -2.751 | 0.773 | 1.54 / 55.9 | element 4, asphere |
| 10 | -1.003 | 0.345 | air | asphere |
| 11 | 1.208 | 0.313 | 1.66 / 20.4 | element 5, asphere |
| 12 | 0.679 | 0.5 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.318 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -36.15 | 3.4338E-01 | -4.0581E-01 | 5.0841E-01 | -4.6433E-01 | 2.7918E-01 | -9.3571E-02 | 1.2517E-02 |
| 3 | -99.5 | 6.5085E-01 | -6.9346E-02 | -3.7883E+00 | 1.9142E+01 | -4.3618E+01 | 5.0757E+01 | -2.3407E+01 |
| 5 | 4.3931 | -1.7385E-02 | 2.6026E-01 | -4.3597E+00 | 2.7076E+01 | -8.7873E+01 | 1.1027E+02 | 0 |
| 6 | -1.0971 | -1.1424E-03 | 5.0867E-01 | -2.4419E+00 | 4.7521E+00 | -5.1328E+00 | 2.2027E+00 | 0 |
| 7 | -10.984 | -2.5718E-01 | 5.6594E-01 | -1.2266E+00 | 1.5816E+00 | -1.2349E+00 | 3.6394E-01 | 0 |
| 8 | -1.8612 | -2.8276E-01 | 3.4401E-01 | -2.7096E-01 | 1.0164E-01 | -9.8766E-03 | -3.0624E-03 | 0 |
| 9 | 1.8107 | 2.2416E-01 | -1.7599E-01 | -1.9957E-02 | 2.6167E-01 | -2.479E-01 | 9.822E-02 | -1.4868E-02 |
| 10 | -1.171 | 9.2094E-02 | 4.3696E-02 | -1.6207E-01 | 1.4335E-01 | -4.1278E-02 | 8.0252E-04 | 8.391E-04 |
| 11 | -9.2524 | -1.682E-01 | 4.4042E-02 | -2.7066E-02 | 1.6463E-02 | -4.8835E-03 | 7.2015E-04 | -4.3498E-05 |
| 12 | -3.9277 | -1.3794E-01 | 5.9372E-02 | -1.823E-02 | 3.2113E-03 | -2.4931E-04 | -4.6E-06 | 1.3709E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.97 | mm | 0.0466 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9
  the focal length is 1.976 mm and the rays meet; with the printed ones it is 2.01 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
