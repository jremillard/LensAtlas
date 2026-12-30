# Miniature camera lens, 6 elements, 2.49 mm, f/2.1

- lens: US11442247B2/table-9
- source: US11442247B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.49
- f_number: 2.1
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 11 aspheric surfaces. The focal length is 2.49 mm at f/2.1, with a half field of 12
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number 2.1 (focal length divided by entrance pupil diameter).
- Half field: 12 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.000 | 0.285 | 1.5371 / 59.7 | element 1 |
| 2 | 3.338 | 0.522 | air | asphere |
| 3 | infinity | 0 | air |  |
| 4 | 7.314 | 0.468 | 1.5371 / 59.7 | element 2, asphere |
| 5 | -1.843 | 0.087 | air | asphere |
| 6 | 11.443 | 0.564 | 1.5371 / 59.7 | element 3, asphere |
| 7 | -1.239 | 0.029 | air | asphere |
| 8 | -248.289 | 0.249 | 1.6689 / 21.9 | element 4, asphere |
| 9 | 2.077 | 0.538 | air | asphere |
| 10 | 2.482 | 0.341 | 1.5371 / 59.7 | element 5, asphere |
| 11 | 1.742 | 0.166 | air | asphere |
| 12 | 3.579 | 0.325 | 1.6689 / 21.9 | element 6, asphere |
| 13 | 2.013 | 0.16 | air | asphere |
| 14 | infinity | 0.21 | 1.5187 / 64.0 | filter or cover glass |
| 15 | infinity | 0.469 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.136E-01 | 1.077E-01 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 2.267E-02 | -1.885E-01 | -1.118E-02 | -5.695E-01 | 0 | 0 | 0 |
| 5 | 0 | -3.544E-03 | -6.393E-01 | 1.25E+00 | -1.171E+00 | 0 | 0 | 0 |
| 6 | 0 | -2.786E-01 | -5.026E-01 | 1.052E+00 | -4.037E-01 | 0 | 0 | 0 |
| 7 | 0 | -1.208E-01 | 2.236E-01 | -2.748E-01 | 2.297E-01 | 0 | 0 | 0 |
| 8 | 0 | 1.646E-01 | 1.476E-02 | -1.637E-01 | 6.415E-02 | 0 | 0 | 0 |
| 9 | 0 | 2.133E-01 | -1.791E-01 | -7.378E-02 | 1.547E-01 | -9.141E-02 | 2.731E-02 | -3.602E-03 |
| 10 | 0 | -2.197E-01 | 1.323E-01 | -2.406E-01 | 3.001E-01 | -1.862E-01 | 5.886E-02 | -7.962E-03 |
| 11 | 0 | -7.109E-02 | -1.297E-01 | 1.145E-01 | -3.423E-02 | -7.412E-03 | 5.25E-03 | -6.378E-04 |
| 12 | 0 | -2.34E-02 | -5.176E-02 | 6.059E-02 | -2.193E-02 | -2.752E-03 | 2.855E-03 | -3.937E-04 |
| 13 | 0 | -1.954E-01 | 6.462E-02 | -1.396E-02 | 1.25E-03 | -5.84E-04 | 2.932E-04 | -4.443E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.49 | mm | 0.0107 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 0.7 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
