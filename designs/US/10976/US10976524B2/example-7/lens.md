# Wide-angle lens, 5 elements, 1.64 mm, f/2.2

- lens: US10976524B2/example-7
- source: US10976524B2
- example: Example 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.64
- f_number: 2.2
- half_field_deg: 62.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Five-piece optical lens system
with a wide field of view". It has 5 elements and 10 aspheric surfaces. The focal length is 1.64 mm
at f/2.2, with a half field of 62.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 62.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | -20.000 | 0.27 | 1.54 / 55.9 | element 1, asphere |
| 3 | 1.742 | 0.57 | air | asphere |
| 4 | infinity | -0.022 | air | stop |
| 5 | 2.787 | 0.742 | 1.54 / 55.9 | element 2, asphere |
| 6 | -1.289 | 0.083 | air | asphere |
| 7 | 2.446 | 0.25 | 1.66 / 20.4 | element 3, asphere |
| 8 | 1.483 | 0.209 | air | asphere |
| 9 | -10.397 | 1.008 | 1.54 / 55.9 | element 4, asphere |
| 10 | -0.700 | 0.104 | air | asphere |
| 11 | 1.487 | 0.32 | 1.66 / 20.4 | element 5, asphere |
| 12 | 0.568 | 0.4 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.425 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1102 | 6.6781E-01 | -1.0012E+00 | 1.3634E+00 | -1.1531E+00 | 5.0032E-01 | -9.418E-02 | 0 |
| 3 | -90 | 2.6042E+00 | -1.0859E+01 | 4.8204E+01 | -1.3283E+02 | 2.1622E+02 | -1.5181E+02 | 0 |
| 5 | 1.1779 | -1.9425E-01 | 3.795E+00 | -5.2477E+01 | 3.4652E+02 | -1.1561E+03 | 1.5025E+03 | 0 |
| 6 | -1.567 | -9.3166E-01 | 3.269E+00 | -9.4016E+00 | 1.3593E+01 | -9.5222E+00 | -5.0493E-01 | 0 |
| 7 | -89.569 | -6.5379E-01 | 1.1033E+00 | -1.023E+00 | -1.084E+00 | 2.2128E+00 | -1.2595E+00 | 0 |
| 8 | -5.6271 | -4.4725E-01 | 8.8861E-01 | -9.8644E-01 | 3.5156E-01 | 2.2838E-01 | -1.7436E-01 | 0 |
| 9 | -99.441 | 1.1904E-01 | -1.8875E-01 | 2.6127E-01 | -2.7459E-01 | 1.3111E-01 | -2.3779E-02 | 0 |
| 10 | -1.383 | 5.3867E-01 | -1.1232E+00 | 1.5819E+00 | -1.4853E+00 | 8.8893E-01 | -3.0306E-01 | 4.5257E-02 |
| 11 | -28.863 | 2.5813E-02 | -4.2668E-01 | 5.6198E-01 | -4.4946E-01 | 2.0182E-01 | -4.445E-02 | 3.7015E-03 |
| 12 | -4.7617 | -1.3149E-01 | 3.5653E-02 | 7.3716E-03 | -1.3795E-02 | 5.9394E-03 | -1.1942E-03 | 9.5992E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.64 | mm | 0.0437 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9
  the focal length is 1.648 mm and the rays meet; with the printed ones it is 1.677 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
