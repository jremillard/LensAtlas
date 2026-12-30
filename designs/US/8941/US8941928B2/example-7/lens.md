# Miniature camera lens, 6 elements, 4.216 mm, f/2.43

- lens: US8941928B2/example-7
- source: US8941928B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.216
- f_number: 2.43
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.216 mm at f/2.43, with a half field of 38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.43 (focal length divided by entrance pupil diameter).
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.169 | air | stop |
| 2 | 1.8844 | 0.649 | 1.53391 / 55.89 | element 1, asphere |
| 3 | 15.7650 | 0.1 | air | asphere |
| 4 | 5.1724 | 0.354 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.1887 | 0.311 | air | asphere |
| 6 | 4.8121 | 0.539 | 1.53391 / 55.89 | element 3, asphere |
| 7 | 85.1822 | 0.42 | air | asphere |
| 8 | -7.7531 | 0.815 | 1.53391 / 55.89 | element 4, asphere |
| 9 | -1.3596 | 0.171 | air | asphere |
| 10 | -2.0916 | 0.604 | 1.63351 / 23.63 | element 5, asphere |
| 11 | -3.7728 | 0.221 | air | asphere |
| 12 | -58.0006 | 0.417 | 1.53391 / 55.89 | element 6, asphere |
| 13 | 2.0636 | 0.3 | air | asphere |
| 14 | infinity | 0.11 | 1.51633 / 64.14 | filter or cover glass |
| 15 | infinity | 0.433 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.485266 | -5.044962E-02 | 2.284568E-01 | -4.438802E-01 | 5.1134E-01 | -3.212543E-01 | 1.341251E-01 | -6.192107E-02 | 2.696919E-02 |
| 3 | 47.92535 | -1.350735E-03 | -2.604294E-02 | 6.179051E-02 | -7.299938E-03 | -1.71178E-02 | -4.41555E-03 | 1.156494E-02 | 5.483393E-04 |
| 4 | -5.808875 | 3.700628E-02 | -2.896247E-01 | 6.454663E-01 | -9.678768E-01 | 9.656284E-01 | -6.021492E-01 | 2.168046E-01 | -4.668295E-02 |
| 5 | -20.90603 | 5.821098E-02 | -8.001037E-02 | 5.566437E-01 | -1.220848E+00 | 1.337199E+00 | -7.706932E-01 | 2.140498E-01 | -2.327551E-02 |
| 6 | 1.31626 | 3.061448E-02 | -9.37024E-02 | -7.909435E-02 | 5.319752E-01 | -8.01851E-01 | 5.271437E-01 | -1.231141E-01 | -3.332056E-04 |
| 7 | -33238.01 | -1.86814E-01 | 9.170755E-01 | -2.68906E+00 | 4.790919E+00 | -5.60895E+00 | 4.249287E+00 | -1.924759E+00 | 3.995238E-01 |
| 8 | 9.24513 | -2.67635E-02 | 3.891735E-02 | 5.960856E-02 | -3.350216E-01 | 4.196185E-01 | -2.203374E-01 | 3.075581E-02 | 3.897703E-03 |
| 9 | -11.89811 | 2.855957E-01 | -3.908204E-01 | -8.230664E-02 | 2.780919E-01 | -1.268654E-01 | 4.538595E-02 | -2.233627E-02 | 4.620578E-03 |
| 10 | -37.69288 | 3.324415E-01 | -2.110745E-01 | -2.354438E-01 | 1.308189E-01 | 5.821255E-02 | -3.126881E-02 | -4.414368E-03 | 2.428079E-03 |
| 11 | -51.39519 | 2.00957E-01 | -1.215653E-01 | -1.245869E-01 | 5.805318E-02 | 2.501876E-02 | -1.04917E-02 | -1.561444E-03 | 6.329665E-04 |
| 12 | 67.01886 | 1.617696E-01 | -4.880019E-01 | 2.705158E-01 | -5.022005E-03 | -4.466006E-02 | 2.14469E-02 | -5.249028E-03 | 5.577392E-04 |
| 13 | -7.002671 | 5.858718E-02 | -2.628532E-01 | 2.289331E-01 | -7.99614E-02 | 9.149897E-04 | 8.073035E-03 | -2.436329E-03 | 2.399016E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.216 | mm | 0.0169 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
