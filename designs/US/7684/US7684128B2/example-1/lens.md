# Miniature camera lens, 3 elements, 3.11 mm, f/3.6

- lens: US7684128B2/example-1
- source: US7684128B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.11
- f_number: 3.6
- half_field_deg: 29.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for
taking image". It has 3 elements and 6 aspheric surfaces. The focal length is 3.11 mm at f/3.6, with
a half field of 29.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 3.6 (focal length divided by entrance pupil diameter).
- Half field: 29.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.28830 | 0.529 | 1.543 / 56.5 | element 1, asphere |
| 2 | 7.47260 | 0.039 | air | asphere |
| 3 | infinity | 0.517 | air | stop |
| 4 | -0.84000 | 0.35 | 1.543 / 56.5 | element 2, asphere |
| 5 | -1.02458 | 0.409 | air | asphere |
| 6 | 2.31374 | 0.722 | 1.543 / 56.5 | element 3, asphere |
| 7 | 1.92126 | 0.3 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.1 | filter or cover glass |
| 9 | infinity | 0.532 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.673941 | 2.54618E-02 | -3.62565E-02 | 8.66766E-02 | -2.53919E-01 | 0 |
| 2 | 0 | -6.13822E-02 | -6.82301E-02 | -2.88409E-01 | 3.49835E-01 | 0 |
| 4 | -3.19395 | -5.21502E-01 | -1.87624E-01 | 3.67504E+00 | -4.60036E+00 | 0 |
| 5 | -0.166409 | 9.31825E-02 | -2.02489E-01 | 1.60997E+00 | -1.01596E+00 | 0 |
| 6 | -10.1617 | -1.12751E-01 | 4.41318E-02 | -4.55468E-03 | 0 | 0 |
| 7 | -5.91751 | -8.05381E-02 | 1.49231E-02 | -4.23526E-03 | 6.08206E-05 | 1.50384E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.11 | mm | 0.0224 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
