# Miniature camera lens, 6 elements, 4.353 mm, f/2.2

- lens: US10197774B1/embodiment-2
- source: US10197774B1
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.353
- f_number: 2.2
- half_field_deg: 41.705
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.353 mm at f/2.2, with a half field of
41.705 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.2 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.705 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.733 | 0.533 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 6.715 | 0.038 | air | asphere |
| 3 | 8.479 | 0.304 | 1.6448 / 22.44 | element 2, asphere |
| 4 | 3.598 | 0.383 | air | asphere |
| 5 | 16.032 | 0.646 | 1.5439 / 55.95 | element 3, asphere |
| 6 | -9.872 | 0.26 | air | asphere |
| 7 | -7.194 | 0.654 | 1.6355 / 23.97 | element 4, asphere |
| 8 | -5.164 | 0.204 | air | asphere |
| 9 | 3.145 | 0.375 | 1.5352 / 56.12 | element 5, asphere |
| 10 | 73.945 | 0.802 | air | asphere |
| 11 | -1.207 | 0.302 | 1.902 / 25.1 | element 6, asphere |
| 12 | -3.438 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.138 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.46826 | -1.1679E-03 | 6.7555E-03 | -2.0528E-02 | -1.0195E-02 | -1.6852E-02 | 6.3686E-03 | -3.1363E-03 |
| 2 | -34.168 | -1.5616E-01 | 9.873E-02 | -3.6429E-02 | -2.9954E-02 | 1.4145E-02 | 3.4992E-03 | -4.7623E-03 |
| 3 | 31.628 | -1.5117E-01 | 1.6724E-01 | -5.3384E-02 | -1.5785E-02 | 2.1983E-02 | 2.1787E-02 | -1.6965E-02 |
| 4 | 6.4104 | -2.5174E-02 | 8.9204E-02 | -5.8142E-02 | 6.9578E-03 | -4.6698E-03 | 7.3941E-02 | -4.4796E-02 |
| 5 | 0 | -7.2616E-02 | -1.0291E-02 | -2.4327E-02 | -2.6957E-02 | 2.7675E-02 | -1.5265E-02 | 2.0431E-02 |
| 6 | -9.3773 | -7.2366E-02 | -1.3944E-02 | 4.3033E-03 | 3.4508E-03 | -1.3792E-02 | 9.6527E-03 | -8.6509E-04 |
| 7 | -211.11 | -1.1587E-01 | 7.1014E-02 | -1.4538E-02 | -2.6597E-04 | 2.4693E-03 | -1.2608E-03 | 1.7979E-04 |
| 8 | 1.3072 | -1.2497E-01 | 6.0405E-02 | -7.6357E-04 | -2.0752E-03 | -3.1928E-04 | 1.0975E-04 | -2.8546E-06 |
| 9 | -14.537 | -6.58E-02 | 6.6177E-03 | -9.0556E-04 | -9.9275E-04 | 5.9083E-04 | -1.8835E-04 | 2.3871E-05 |
| 10 | 0 | 2.3226E-02 | -3.2416E-02 | 9.3208E-03 | -1.5456E-03 | 1.7113E-04 | -1.8182E-05 | 2.3914E-07 |
| 11 | -1.9678 | 1.9053E-02 | -1.6491E-02 | 5.712E-03 | -9.9629E-04 | 9.0792E-05 | -3.991E-06 | 1.0775E-07 |
| 12 | -18.85 | 4.1737E-03 | -8.1335E-03 | 2.6949E-03 | -5.0724E-04 | 5.3022E-05 | -2.6628E-06 | 5.5989E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.353 | mm | 0.0174 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop, field and focal length were added in the second check from the tables and the text of the
  patent.
