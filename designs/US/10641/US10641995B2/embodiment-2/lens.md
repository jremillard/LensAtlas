# Miniature camera lens, 6 elements, 3.705 mm, f/2

- lens: US10641995B2/embodiment-2
- source: US10641995B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.705
- f_number: 2
- half_field_deg: 43.47
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.705 mm at f/2, with a half field of 43.47
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.118 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.521 | 0.259 | 1.5421 / 29.32 | element 1, asphere |
| 2 | 3.357 | 0.071 | air | asphere |
| 3 | 3.075 | 0.656 | 1.5506 / 66.68 | element 2, asphere |
| 4 | 27.981 | 0.066 | air | asphere |
| 5 | 3.765 | 0.242 | 1.6062 / 23.5 | element 3, asphere |
| 6 | 2.452 | 0.179 | air | asphere |
| 7 | 5.961 | 0.553 | 1.5173 / 70.05 | element 4, asphere |
| 8 | -42.267 | 0.531 | air | asphere |
| 9 | -3.775 | 0.459 | 2.012 / 70.05 | element 5, asphere |
| 10 | -6.35 | 0.093 | air | asphere |
| 11 | 1.656 | 0.926 | 2.0931 / 64.54 | element 6, asphere |
| 12 | 1.348012 | 0.497 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.491 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.60163 | -2.8995154E-02 | -1.043708E-02 | -1.1892808E-02 | 3.0115208E-02 | 2.010298E-03 | -4.901857E-03 | -1.04E-02 |
| 2 | 4.2216 | -1.6076209E-02 | -6.4151593E-02 | 4.3033453E-02 | 1.5864853E-02 | -2.4522037E-02 | -3.2120543E-02 | 7.924706E-03 |
| 3 | 6.9194 | 7.190202E-03 | -5.5326519E-02 | -4.1840881E-02 | 2.0906941E-02 | -1.006856E-02 | 1.030812E-02 | -6.5152251E-02 |
| 4 | -844.14 | -6.4064932E-02 | 2.2978959E-02 | -1.3319502E-01 | 5.899504E-02 | 9.249691E-03 | -1.4084563E-02 | 5.63E-04 |
| 5 | -9.38 | -1.4886841E-01 | 3.1041985E-02 | -2.5324351E-02 | -3.244486E-02 | 8.4204415E-02 | -3.3413801E-02 | 1.044876E-03 |
| 6 | -10.276 | -2.020236E-02 | 3.5404505E-02 | -1.3480449E-01 | 2.0276398E-01 | -1.2299447E-01 | 3.3452626E-02 | -4.205375E-03 |
| 7 | -36.267 | 8.027473E-03 | -1.2715316E-02 | 6.7352467E-02 | -5.5904946E-02 | -2.713083E-03 | 2.4789631E-02 | -9.06E-03 |
| 8 | 734.03 | -1.9734826E-02 | -8.1368957E-02 | 1.2501153E-01 | -9.6983265E-02 | 4.2805321E-02 | -6.488875E-03 | -2.58E-04 |
| 9 | -78.339 | 1.4742664E-01 | -2.9512786E-01 | 3.9482505E-01 | -4.3867585E-01 | 3.048878E-01 | -1.16E-01 | 1.7907436E-02 |
| 10 | -2.7296 | -9.5221727E-02 | 2.1070371E-01 | -2.6284958E-01 | 1.743243E-01 | -6.5234599E-02 | 1.2688444E-02 | -9.79E-04 |
| 11 | -12.125 | -9.5221727E-02 | 3.0865793E-02 | -3.19606E-03 | 4.90822E-05 | 4.14474E-05 | 1.39163E-06 | -1.01E-06 |
| 12 | -7.1092 | -1.3699984E-01 | 1.5882362E-02 | -2.68205E-03 | 1.84E-04 | 2.87E-06 | -6.17E-07 | -1.41E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.705 | mm | 0.0148 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop, field and focal length were added in the second check from the tables and the text of the
  patent.
- Unclear: the patent prints the same A4 for surfaces 10 and 11, to the last digit, in every
  embodiment of this family. One of them must be a copying fault, most likely the one of surface 11,
  and the true value is lost. The table is kept as printed; light from the edge of the field is not
  focused sharply.
