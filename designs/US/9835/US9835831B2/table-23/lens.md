# Miniature camera lens, 7 elements, 7.963 mm, f/1.2

- lens: US9835831B2/table-23
- source: US9835831B2
- example: Table 23, TABLE-US-00023 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.963
- f_number: 1.2
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 7.963 mm at
f/1.2, with a half field of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.4993 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.25741102 | 4.194 | 1.65 / 21.4 | element 1, asphere |
| 2 | 249.1225869 | 0.756 | air | asphere |
| 3 | 35.33386893 | 1.38 | 1.565 / 58 | element 2 |
| 4 | 5.237191673 | 5.183 | air | asphere |
| 5 | 9.353367306 | 1.633 | 1.55 / 56.5 | element 3, asphere |
| 6 | -731.5920373 | 0.05 | air | asphere |
| 7 | infinity | 1.265 | air | stop, asphere |
| 8 | -4.269794289 | 1.539 | 1.65 / 21.4 | element 4, asphere |
| 9 | -7.022091895 | 0.05 | air | asphere |
| 10 | 26.01930755 | 5.494 | 1.565 / 58 | element 5, asphere |
| 11 | -10.74451776 | 0.05 | air | asphere |
| 12 | 13.31994285 | 6.926 | 1.565 / 58 | element 6, asphere |
| 13 | -16.27410602 | 3.385 | air | asphere |
| 14 | -8.075088802 | 0.87 | 1.65 / 21.4 | element 7, asphere |
| 15 | -16.06479743 | 0.3 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 1.725 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.7259491 | 6.063994E-05 | 3.106379E-07 | 7.03707E-09 | 1.847E-11 | -6.9E-13 | 0 |
| 2 | 50 | 2.538166E-04 | 1.510051E-06 | 3.273984E-08 | 4.391E-10 | -9.58E-12 | 7E-14 |
| 4 | 7.032207 | -5.64585E-05 | 8.820465E-06 | 2.27492E-08 | -1.9174E-09 | 6.62E-12 | 4E-14 |
| 5 | -0.9630902 | 5.076614E-04 | 9.249612E-07 | 8.824704E-07 | 2.278497E-08 | -1.10084E-09 | 5.46E-12 |
| 6 | 0.9539991 | -2.373762E-04 | -1.167773E-05 | 2.041107E-06 | -1.142338E-08 | -9.73638E-09 | 4.5166E-10 |
| 7 | -50 | -5.368718E-04 | 8.509966E-06 | 4.016836E-07 | 4.836128E-08 | -7.58346E-09 | 4.2202E-10 |
| 8 | -0.2096807 | 4.498802E-03 | -1.075804E-05 | -7.841815E-07 | 2.845209E-08 | 5.70849E-09 | -3.092E-11 |
| 9 | -3.552125 | 1.783222E-03 | 1.129836E-05 | -5.336123E-07 | -4.8514E-10 | -2.19E-11 | -2.75E-12 |
| 10 | -47.37869 | -3.51253E-04 | 9.947697E-06 | -2.123288E-07 | -2.45431E-09 | 2.9766E-10 | -4.76E-12 |
| 11 | 0.4928003 | -3.205531E-04 | 4.753289E-06 | -6.764542E-08 | -1.7154E-09 | 2.994E-11 | -6E-14 |
| 12 | 0.4371738 | 8.511538E-05 | -1.481707E-06 | 7.64132E-09 | -1.6241E-10 | -1.92E-12 | 5E-14 |
| 13 | -19.87535 | 4.739271E-05 | -1.077151E-06 | -3.657354E-08 | -1.2232E-10 | 1.138E-11 | -3E-14 |
| 14 | -0.08551448 | 1.851742E-04 | 2.069437E-06 | 3.531386E-08 | 3.9041E-10 | -2.621E-11 | 3.6E-13 |
| 15 | -2.740577 | 5.330067E-04 | 6.847817E-06 | -1.15663E-09 | -1.58224E-09 | -2.478E-11 | 5.6E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.9627 | mm | 0.0319 | printed | TABLE-US-00023 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 38.852 | mm | 0.311 | printed | TABLE-US-00023 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.031 | mm | 0.0882 | printed | TABLE-US-00023 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.751 | mm | 0.134 | printed | TABLE-US-00023 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -21.345 | mm | 0.171 | printed | TABLE-US-00023 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 14.184 | mm | 0.113 | printed | TABLE-US-00023 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 14.119 | mm | 0.113 | printed | TABLE-US-00023 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -25.888 | mm | 0.207 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants.
- **Doubtful values** `f_element1` (calculated 39.1784), `f_element7` (calculated -26.0987): printed
  focal length is at the 555 nm reference wavelength, the indices are d-line values.
- Rays near the edge of the pupil do not reach the focus with the printed numbers and F-number. The
  aspheric terms are printed with few digits, and rounding alone can cause this.
