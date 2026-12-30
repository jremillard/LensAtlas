# Miniature camera lens, 5 elements, 3.698 mm, f/2.45

- lens: US11966028B2/table-4
- source: US11966028B2
- example: Table 3, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.698
- f_number: 2.45
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI LIANYI OPTICS CO., LTD from the patent "Optical lens, camera
module and front camera". It has 5 elements and 10 aspheric surfaces. The focal length is 3.698 mm
at f/2.45.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: 0.04 behind surface 1, as printed in the patent.
- F-number 2.45 (focal length divided by entrance pupil diameter).
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.525599 | 0.86016 | 1.54 / 55.9 | element 1, asphere |
| 2 | 12.58695 | 0.029814 | air | asphere |
| 3 | 13.75024 | 0.214933 | 1.67 / 19.2 | element 2, asphere |
| 4 | 3.655783 | 0.240806 | air | asphere |
| 5 | 4.642287 | 0.329654 | 1.64 / 23.5 | element 3, asphere |
| 6 | 4.711238 | 0.331518 | air | asphere |
| 7 | -8.34898 | 0.784346 | 1.54 / 55.9 | element 4, asphere |
| 8 | -1.26053 | 0.473649 | air | asphere |
| 9 | -1.3637 | 0.371082 | 1.53 / 55.6 | element 5, asphere |
| 10 | 5.533682 | 0.3 | air | asphere |
| 11 | infinity | 0.21 | 1.51 / 64 | filter or cover glass |
| 12 | infinity | 0.338933 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.40713 | -1.544E-02 | 1.29098E-01 | -3.6539E-01 | 2.4211E-01 | 1.484939E+00 | -5.77427E+00 | 9.945184E+00 | -8.62706E+00 | 2.99846E+00 |
| 2 | -188.733 | -1.4845E-01 | 1.44098E-01 | 1.6345E-02 | -9.1754E-01 | -1.2966E-01 | 3.991556E+00 | 1.86152E+00 | -1.28428E+01 | 8.210556E+00 |
| 3 | 0 | -1.2963E-01 | 4.82534E-01 | -1.03066E+00 | 3.90991E-01 | 1.271013E+00 | 4.65357E-01 | -2.30873E+00 | 2.58062E-01 | 6.9229E-01 |
| 4 | 7.019988 | -1.953E-02 | 2.3263E-01 | -4.1578E-01 | 6.99897E-01 | -1.23393E+00 | 2.35559E-01 | 5.405667E+00 | -9.6722E+00 | 5.230547E+00 |
| 5 | 0.47501 | -1.7744E-01 | 7.7406E-02 | 2.25143E-01 | -1.40166E+00 | 2.85991E+00 | -1.88266E+00 | -2.19768E+00 | 4.20485E+00 | -1.9484E+00 |
| 6 | 0 | -1.652E-01 | 1.41139E-01 | -1.9426E-01 | 1.43606E-01 | -5.893E-02 | 1.00532E-01 | -1.5161E-01 | 9.8592E-02 | -2.364E-02 |
| 7 | 3.072917 | -1.2507E-01 | 1.03008E-01 | -7.234E-02 | 8.033E-03 | -9.36E-03 | 1.3568E-02 | 8.022E-03 | -8.87E-03 | 1.696E-03 |
| 8 | -0.56986 | 5.2052E-02 | 2.7514E-02 | 3.029E-03 | -1.52E-03 | 6E-05 | -4E-04 | -6.8E-05 | 1.23E-04 | -2.1E-05 |
| 9 | -0.75059 | 8.5556E-02 | -5.65E-03 | 2.14E-04 | 6.93E-05 | -8.7E-06 | -9.7E-07 | 4.54E-07 | -4.5E-08 | 1.91E-09 |
| 10 | 2.542262 | -5.489E-02 | 1.3786E-02 | -3.27E-03 | 3.58E-04 | -5E-06 | -2.6E-06 | -3.1E-07 | 1.43E-07 | -1E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.698 | mm | 0.0608 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.544 for 1.54 / 55.9, 1.639 for 1.64 / 23.5,
  1.671 for 1.67 / 19.2 the focal length is 3.691 mm and the rays meet; with the printed ones it is
  3.755 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
