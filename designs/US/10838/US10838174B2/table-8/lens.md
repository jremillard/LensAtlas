# Miniature camera lens, 6 elements, 3.5287 mm, f/1.8439

- lens: US10838174B2/table-8
- source: US10838174B2
- example: Table 7, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5287
- f_number: 1.8439
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI LIANYI OPTICS CO., LTD. from the patent "Miniature imaging lens".
It has 6 elements and 11 aspheric surfaces. The focal length is 3.5287 mm at f/1.8439.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.357 behind surface 1, as printed in the patent.
- F-number 1.8439 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image: surface 15, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3230 | 0.5922 | 1.54 / 56 | element 1, asphere |
| 2 | 6.3256 | 0.0489 | air | asphere |
| 3 | 5.6162 | 0.22 | 1.66 / 20.4 | element 2, asphere |
| 4 | 2.6061 | 0.2593 | air | asphere |
| 5 | 23.2371 | 0.2738 | 1.54 / 56 | element 3, asphere |
| 6 | -7.6511 | 0.0638 | air | asphere |
| 7 | -5.2903 | 0.2401 | 1.65 / 21.5 | element 4 |
| 8 | -15.8598 | 0.326 | air | asphere |
| 9 | 33.1503 | 0.58 | 1.54 / 56 | element 5, asphere |
| 10 | -1.2879 | 0.1459 | air | asphere |
| 11 | -3.9213 | 0.3999 | 1.53 / 55.7 | element 6, asphere |
| 12 | 1.2970 | 0.2 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.590161 | air |  |
| 15 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.2552 | -1.652E-02 | 4.901E-03 | 3.071E-02 | -2.197E-01 | 3.401E-01 | -2.035E-01 | 0 | 0 | 0 |
| 2 | 45.5178 | -2.31E-01 | 4.495E-01 | -4.883E-01 | -3.528E-02 | 4.689E-01 | -3.482E-01 | 0 | 0 | 0 |
| 3 | 38.3069 | -3.076E-01 | 7.59E-01 | -1.078E+00 | 8.536E-01 | -3.137E-01 | 0 | 0 | 0 | 0 |
| 4 | 7.3948 | -1.344E-01 | -2.561E-02 | 3.026E+00 | -1.619E+01 | 4.217E+01 | -5.613E+01 | 3.07E+01 | 0 | 0 |
| 5 | 91.5481 | -8.854E-02 | -6.102E-01 | 3.395E+00 | -1.615E+01 | 4.28E+01 | -6.056E+01 | 3.543E+01 | 0 | 0 |
| 6 | -81.9861 | 4.862E-02 | -7.289E-01 | 2.847E+00 | -9.71E+00 | 1.83E+01 | -1.838E+01 | 7.859E+00 | 0 | 0 |
| 8 | 66.847 | -1.427E-01 | 3.591E-01 | -1.232E+00 | 2.697E+00 | -3.051E+00 | 1.848E+00 | -5.724E-01 | 7.038E-02 | 0 |
| 9 | 10 | 2.616E-02 | -9.483E-03 | -2.964E-02 | -5.036E-01 | 1.172E+00 | -1.322E+00 | 8.253E-01 | -2.637E-01 | 3.336E-02 |
| 10 | -9.854 | -9.251E-03 | 3.054E-01 | -4.681E-01 | 2.874E-01 | -8.607E-02 | 8.263E-03 | 3.162E-03 | -1.245E-03 | 1.399E-04 |
| 11 | 2.3655 | -9.087E-02 | 3.937E-02 | -2.034E-03 | 7.211E-04 | -6.855E-04 | 1.303E-04 | -5.386E-06 | 0 | 0 |
| 12 | -10.493 | -1.221E-01 | 4.969E-02 | -1.336E-03 | -2.061E-02 | 1.599E-02 | -5.984E-03 | 1.234E-03 | -1.347E-04 | 6.139E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5287 | mm | 0.0632 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.3598 for the last distance. There the rays do not meet: they come together
  0.5902 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.531 for 1.53 / 55.7,
  1.544 for 1.54 / 56, 1.661 for 1.66 / 20.4 the focal length is 3.524 mm and the rays meet; with
  the printed ones it is 3.589 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
