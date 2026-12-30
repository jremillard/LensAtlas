# Miniature camera lens, 7 elements, 4.65 mm, f/1.8

- lens: US11181719B2/example-3
- source: US11181719B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: 1.8
- half_field_deg: 40
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.65 mm at f/1.8, with a
half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.82391792 | 0.7125976 | 1.546 / 56.114 | element 1, asphere |
| 2 | 7.84659281 | 0.0641189 | air | asphere |
| 3 | 7.25645695 | 0.2 | 1.669 / 20.353 | element 2, asphere |
| 4 | 3.22746768 | 0.1833442 | air | stop, asphere |
| 5 | 3.55978049 | 0.289782 | 1.546 / 56.114 | element 3, asphere |
| 6 | 5.37540447 | 0.3323457 | air | asphere |
| 7 | 108.917864 | 0.3185673 | 1.546 / 56.114 | element 4, asphere |
| 8 | -25.473189 | 0.3581803 | air | asphere |
| 9 | -10.246565 | 0.32 | 1.658 / 21.494 | element 5, asphere |
| 10 | -2511.6237 | 0.1796019 | air | asphere |
| 11 | 2.24163583 | 0.5032143 | 1.658 / 21.494 | element 6, asphere |
| 12 | 2.29949488 | 0.405792 | air | asphere |
| 13 | 2.25160113 | 0.563893 | 1.537 / 55.711 | element 7, asphere |
| 14 | 1.62924582 | 0.1385632 | air | asphere |
| 15 | infinity | 0.11 | 1.519 / 64.197 |  |
| 16 | infinity | 0.7200239 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.05681 | -3.82E-03 | 5.709E-03 | -1.903E-02 | 1.7159E-02 | -9.24E-03 | 1.372E-03 | -9.6E-05 |
| 2 | -25.6173 | -1.646E-02 | -7.616E-02 | 1.32063E-01 | -1.1427E-01 | 5.4558E-02 | -1.426E-02 | 1.526E-03 |
| 3 | -23.4928 | -3.092E-02 | -7.642E-02 | 2.05444E-01 | -2.0566E-01 | 1.15946E-01 | -3.485E-02 | 4.323E-03 |
| 4 | -2.4185 | -2.9E-02 | -2.587E-02 | 1.1758E-01 | -1.178E-01 | 4.8002E-02 | 1.085E-02 | -9.84E-03 |
| 5 | 1.638831 | -5.58E-02 | 1.053E-03 | -2.38E-02 | 7.7823E-02 | -7.273E-02 | 5.4265E-02 | -1.613E-02 |
| 6 | -1.64854 | -3.653E-02 | -8.16E-03 | 3.5786E-02 | -8.42E-02 | 1.48028E-01 | -1.0368E-01 | 3.1151E-02 |
| 7 | 99 | -7.525E-02 | 4.3317E-02 | -2.362E-01 | 4.48729E-01 | -4.7604E-01 | 2.73589E-01 | -6.373E-02 |
| 8 | 87.32309 | -4.708E-02 | 3.053E-03 | -9.209E-02 | 1.3981E-01 | -1.0712E-01 | 4.5592E-02 | -7.72E-03 |
| 9 | 3.284997 | 4.5871E-02 | -1.2833E-01 | 1.59561E-01 | -1.6448E-01 | 9.4896E-02 | -2.78E-02 | 3.303E-03 |
| 10 | -99 | -3.644E-02 | -3.317E-02 | 6.3386E-02 | -6.646E-02 | 3.3384E-02 | -7.63E-03 | 6.44E-04 |
| 11 | -16.0412 | 4.354E-03 | -6.522E-02 | 5.9141E-02 | -4.06E-02 | 1.4529E-02 | -2.41E-03 | 1.49E-04 |
| 12 | -18.2699 | -2.906E-02 | 1.6429E-02 | -1.576E-02 | 5.873E-03 | -1.16E-03 | 1.24E-04 | -5.6E-06 |
| 13 | -0.89844 | -3.3707E-01 | 1.57271E-01 | -4.452E-02 | 7.967E-03 | -8.5E-04 | 4.89E-05 | -1.1E-06 |
| 14 | -0.82188 | -2.6788E-01 | 1.25454E-01 | -4.542E-02 | 1.1249E-02 | -1.79E-03 | 1.73E-04 | -9.2E-06 |

| surface | A18 |
|---|---|
| 1 | 0 |
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |
| 13 | -5.4E-09 |
| 14 | 2.05E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.178 | mm | 0.0334 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.893 | mm | 0.0711 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 18.275 | mm | 0.146 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 37.848 | mm | 0.303 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.676 | mm | 0.125 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 30.527 | mm | 0.244 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -16.07 | mm | 0.129 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.0 deg | 4 | mm | 0.08 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Index: the patent does not say for which light it is. 4 of the 5 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.519 is the glass
  with 1.51680 at the d line.
