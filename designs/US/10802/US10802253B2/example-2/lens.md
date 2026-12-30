# Miniature camera lens, 6 elements, 2.63 mm, f/2.2

- lens: US10802253B2/example-2
- source: US10802253B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.63
- f_number: 2.2
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 2.63 mm at f/2.2, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.1321 | 0.383 | 1.639 / 23.25 | element 1, asphere |
| 2 | -6.5775 | 0.1287 | air | asphere |
| 3 | 1.1425 | 0.2991 | 1.661 / 20.37 | element 2, asphere |
| 4 | 1.0223 | 0.3754 | air | asphere |
| 5 | infinity | 0.0672 | air | stop |
| 6 | 3.1398 | 0.5902 | 1.544 / 55.86 | element 3, asphere |
| 7 | -1.5854 | 0.451 | air | asphere |
| 8 | -1.1845 | 0.3 | 1.661 / 20.37 | element 4, asphere |
| 9 | -2.4107 | 0.0504 | air | asphere |
| 10 | -1.345 | 0.4066 | 1.535 / 55.66 | element 5, asphere |
| 11 | -1.5251 | 0.02 | air | asphere |
| 12 | 1.2408 | 0.8962 | 1.614 / 25.58 | element 6, asphere |
| 13 | 1.3629 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.4286 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -18.17491 | 2.1693E-01 | -2.044728E-01 | 1.578102E-01 | -8.20143E-02 | 2.707716E-02 | -5.246273E-03 | 4.467945E-04 |
| 2 | 0 | 2.760606E-01 | -3.769306E-01 | 4.046169E-01 | -2.858376E-01 | 1.203639E-01 | -2.769246E-02 | 2.696449E-03 |
| 3 | 0 | -1.633671E-01 | -1.334469E-01 | -4.875305E-01 | 1.819717E+00 | -2.801462E+00 | 2.182264E+00 | -6.862093E-01 |
| 4 | 0 | -2.789724E-01 | 3.433659E-01 | -3.499424E-01 | -6.487926E+00 | 3.830395E+01 | -8.069989E+01 | 6.565273E+01 |
| 6 | 0 | -2.311904E-02 | -2.467144E-01 | 1.993419E+00 | -1.116826E+01 | 3.10139E+01 | -4.097793E+01 | 1.983074E+01 |
| 7 | -0.1882321 | -1.868436E-01 | 5.277028E-02 | -5.722112E-01 | 2.128245E+00 | -4.465361E+00 | 4.277189E+00 | -1.28073E+00 |
| 8 | 0 | -9.528093E-01 | 3.092423E+00 | -1.096615E+01 | 3.151884E+01 | -4.961779E+01 | 3.938667E+01 | -1.243537E+01 |
| 9 | -20.89905 | -4.878227E-01 | 1.188854E+00 | -6.126587E+00 | 1.454528E+01 | -1.596661E+01 | 8.402463E+00 | -1.728885E+00 |
| 10 | 0 | 1.495585E+00 | -3.519234E+00 | 4.21543E+00 | -2.976992E+00 | 1.549548E+00 | -6.243346E-01 | 1.292875E-01 |
| 11 | 0 | -1.525222E-01 | 1.642551E+00 | -3.630374E+00 | 3.813803E+00 | -2.079363E+00 | 5.70678E-01 | -6.220736E-02 |
| 12 | -15.88819 | -5.922317E-02 | -2.202408E-01 | 2.909752E-01 | -1.668678E-01 | 5.170383E-02 | -8.45955E-03 | 5.686897E-04 |
| 13 | -0.9109162 | -2.863073E-01 | 1.446508E-01 | -5.508812E-02 | 1.418476E-02 | -2.335886E-03 | 2.196924E-04 | -8.980117E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.63 | mm | 0.025 | printed | lens table of Example 2 in text.md |
| ih | image height of the chief ray, magnitude | None deg | 3.26 | mm | 0.0652 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 2.643 mm and the patent prints 2.63. The cause is not known; real
  rays focus sharply at the printed image plane. The tolerance of the expected value is wide enough
  for this.
- The field was added in the second check from the text of the patent.
