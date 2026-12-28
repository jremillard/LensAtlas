# Miniature camera lens, 5 elements, 3.905 mm, f/2.4

- lens: US9329363B2/example-3
- source: US9329363B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.905
- f_number: 2.4
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.905 mm at f/2.4, with a half field of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.104 | air | stop |
| 2 | 2.08842 | 0.757 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -3.14469 | 0.111 | air | asphere |
| 4 | -8.74042 | 0.259 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 3.73938 | 0.587 | air | asphere |
| 6 | -2.10606 | 0.65 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -0.87345 | 0.1 | air | asphere |
| 8 | -5.85937 | 0.365 | 1.63351 / 23.63 | element 4, asphere |
| 9 | -8.78527 | 0.137 | air | asphere |
| 10 | 12.2515 | 0.25 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.1117 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.773 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|
| 2 | -9.950776 | -2.8819146E-02 | 8.3362242E-01 | -2.7256185E+00 | 4.0389177E+00 | -3.0262431E+00 | 7.978998E-01 |
| 3 | 6.9329736 | -5.0164136E-02 | 2.3163329E-01 | -1.6348672E+00 | 3.2454399E+00 | -2.7247938E+00 | 8.4375741E-01 |
| 4 | 15.827837 | 4.352414E-02 | 3.9015697E-02 | -1.108351E+00 | 2.0977634E+00 | -1.3246539E+00 | 2.8967205E-01 |
| 5 | -19.901273 | 1.9164845E-01 | -3.0916803E-01 | 4.6858552E-01 | -6.4277752E-01 | 5.8292161E-01 | -1.769356E-01 |
| 6 | -2.9850337 | -3.1477853E-02 | 5.1375931E-03 | 2.5470982E-01 | -3.3271463E-01 | 1.862958E-01 | -4.6412029E-02 |
| 7 | -3.7786889 | -2.0977374E-01 | 2.216357E-01 | 4.9172891E-02 | -2.5695564E-01 | 2.8563651E-01 | -1.0249762E-01 |
| 8 | -20.093059 | 1.6359632E-01 | -3.3225831E-01 | 4.0962519E-01 | -3.329537E-01 | 1.4538486E-01 | -2.4992116E-02 |
| 9 | -0.87557202 | 1.7651285E-02 | -1.7043629E-01 | 3.4368553E-01 | -3.0381806E-01 | 1.229024E-01 | -1.8469478E-02 |
| 10 | 5.4727627 | -1.716201E-01 | -1.0227498E-01 | 3.6571766E-01 | -2.7604267E-01 | 9.1485325E-02 | -1.1636003E-02 |
| 11 | -5.3760231 | -2.9228085E-01 | 3.2990842E-01 | -1.7295811E-01 | 4.623567E-02 | -5.1320064E-03 | -5.5159155E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.905 | mm | 0.0156 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.412 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
