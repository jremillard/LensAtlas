# Miniature camera lens, 4 elements, 1.049 mm, f/1.8

- lens: US10088651B2/embodiment-2
- source: US10088651B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.049
- f_number: 1.8
- half_field_deg: 44.04
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.049 mm at
f/1.8, with a half field of 44.04 degrees.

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
- Half field: 44.04 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.014 | air | stop |
| 2 | 0.837960223 | 0.205 | 1.545 / 55.96 | element 1, asphere |
| 3 | -18.59033378 | -0.01 | air | asphere |
| 4 | infinity | 0.081 | air |  |
| 5 | 21.52043025 | 0.17 | 1.642 / 22.46 | element 2, asphere |
| 6 | 6.477344999 | 0.071 | air | asphere |
| 7 | -0.828212175 | 0.353 | 1.545 / 55.96 | element 3, asphere |
| 8 | -0.231775244 | 0.031 | air | asphere |
| 9 | -6.44303842 | 0.182 | 1.642 / 22.46 | element 4, asphere |
| 10 | 0.376358575 | 0.147 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.13 |  |
| 12 | infinity | 0.205 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.000000709887 | -2.71279E-02 | -6.386616E+00 | -2.245655E+02 | 3.919082E+03 | -2.560897E+04 | 0 | 0 |
| 3 | -0.000000007916005 | -1.321686E+00 | -3.261648E+01 | 2.403938E+02 | -1.425636E+03 | 7.860418E+02 | 0 | 0 |
| 5 | -0.0000001008458 | -3.188798E+00 | 4.360597E+01 | -1.6E+03 | 1.991105E+04 | -1.198133E+05 | 2.992026E+05 | 0 |
| 6 | -0.000000004307876 | 3.498128E-01 | 2.46978E+01 | -6.083599E+02 | 5.816788E+03 | -2.745636E+04 | 4.957855E+04 | 0 |
| 7 | -0.9863567 | -5.117665E-01 | 1.138201E+02 | -2.058942E+03 | 2.090531E+04 | -1.20582E+05 | 3.60267E+05 | -4.296466E+05 |
| 8 | -3.891665 | -3.455699E+00 | 1.508791E+02 | -4.82245E+03 | 8.092848E+04 | -7.988709E+05 | 4.837234E+06 | -1.766785E+07 |
| 9 | -22.77155 | 1.606509E+01 | -3.125691E+02 | 3.244658E+03 | -2.107312E+04 | 8.746492E+04 | -2.333348E+05 | 3.964004E+05 |
| 10 | -0.799245 | -7.832275E+00 | 3.501337E+01 | -1.381333E+02 | 3.934555E+02 | -9.181633E+02 | 1.855243E+03 | -2.826134E+03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 3.579891E+07 | -3.094006E+07 |
| 9 | -4.090689E+05 | 2.056724E+05 |
| 10 | 2.562386E+03 | -9.943657E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0488 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.475 | mm | 0.0118 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.372 | mm | 0.115 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.488 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.543 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -14.4977): printed focal lengths are computed at the
  555 nm reference wavelength; the table's low-Abbe index is a d-line value.
