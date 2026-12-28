# Miniature camera lens, 4 elements, 1.96 mm, f/2.35

- lens: US8730594B2/table-9
- source: US8730594B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.96
- f_number: 2.35
- half_field_deg: 36.23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens for solid-state
image pickup element". It has 4 elements and 8 aspheric surfaces. The focal length is 1.96 mm at
f/2.35, with a half field of 36.23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.02 | air | stop |
| 2 | 1.1004 | 0.412 | 1.5346 / 56.2 | element 1, asphere |
| 3 | -2.1278 | 0.062 | air | asphere |
| 4 | -4.0183 | 0.24 | 1.6142 / 25.6 | element 2, asphere |
| 5 | 1.5551 | 0.161 | air | asphere |
| 6 | -4.0814 | 0.513 | 1.5441 / 56 | element 3, asphere |
| 7 | -0.3904 | 0.02 | air | asphere |
| 8 | -85 | 0.24 | 1.5346 / 56.2 | element 4, asphere |
| 9 | 0.4239 | 0.225 | air | asphere |
| 10 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.41632937 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.511 | 1.623E-01 | -7.011E-01 | 2.302E-01 | -4.852E+01 | 1.7E+02 | 0 | 0 |
| 3 | 0.1503 | -7.668E-01 | -1.279E+00 | 5.115E+00 | -1.129E+01 | 6.717E+01 | 0 | 0 |
| 4 | -29.66 | -1.113E+00 | -1.51E+00 | 1.314E+01 | -1.247E+00 | 4.368E+01 | 0 | 0 |
| 5 | 5.728 | -4.084E-01 | -6.651E-02 | -1.706E+00 | 5.534E+00 | 8.884E+00 | -5.674E+01 | 0 |
| 6 | 23.38 | 4.453E-01 | -4.017E-01 | 2.886E+00 | -4.203E+00 | -7.417E+00 | 4.262E+01 | -7.124E+01 |
| 7 | -4.273 | -8.588E-01 | 2.081E+00 | -2.287E+00 | 5.416E+00 | 3.477E+00 | -3.846E+00 | -1.944E+01 |
| 8 | 0 | -5.138E-01 | -2.253E+00 | 9.62E+00 | -1.459E+01 | 1.022E+01 | -6.805E+00 | 5.224E+00 |
| 9 | -6.928 | -7.283E-01 | 9.636E-01 | -9.436E-01 | 4.129E-01 | 4.873E-02 | -1.532E-01 | 3.327E-02 |
| 11 | 5.115 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.96 | mm | 0.00784 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
