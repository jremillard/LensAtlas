# Miniature camera lens, 6 elements, 3.735 mm, f/1.8

- lens: US10585264B2/embodiment-2
- source: US10585264B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.735
- f_number: 1.8
- half_field_deg: 43.23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.735 mm at f/1.8, with a half field of
43.23 degrees.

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
- Half field: 43.235 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.061 | air | stop in the patent, stop |
| 2 | 3.274 | 0.621 | 1.9809 / 40 | 1 in the patent, element 1, asphere |
| 3 | 7.159 | 0.073 | air | 2 in the patent, asphere |
| 4 | 5.509 | 0.602 | 1.5085 / 48.6 | 3 in the patent, element 2, asphere |
| 5 | -10.989 | 0.068 | air | 4 in the patent, asphere |
| 6 | -4.816 | 0.253 | 1.6107 / 25.3 | 5 in the patent, element 3, asphere |
| 7 | -2.349 | 0.078 | air | 6 in the patent, asphere |
| 8 | -1.588 | 0.225 | 1.615 / 25.3 | 7 in the patent, element 4, asphere |
| 9 | -7.501 | 0.102 | air | 8 in the patent, asphere |
| 10 | 4.959 | 0.987 | 1.544 / 56.2 | 9 in the patent, element 5, asphere |
| 11 | -1.962 | 0.771 | air | 10 in the patent, asphere |
| 12 | -2.557 | 0.53 | 2.0552 / 42.03 | 11 in the patent, element 6, asphere |
| 13 | 4.764913 | 0.264 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.131 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.1345 | -4.1058043E-02 | -5.524594E-03 | -5.44446E-04 | -2.1787246E-02 | 2.8019981E-02 | -1.7818745E-02 | 2.388546E-03 |
| 3 | 29.621 | -1.8072823E-01 | 6.4342608E-02 | -3.1418256E-02 | 8.568291E-03 | -2.814392E-03 | -2.253499E-03 | 6.49502E-04 |
| 4 | 17.186 | -1.9695018E-01 | 4.9433501E-02 | 2.279364E-02 | -1.9467865E-02 | 1.1065387E-02 | -1.1049152E-02 | 1.037305E-03 |
| 5 | -167.46 | -1.0193339E-01 | -1.6975251E-01 | 1.6985703E-01 | -5.0468424E-02 | 3.125915E-03 | -1.287977E-03 | 8.85E-05 |
| 6 | 9.3401 | -6.7458677E-02 | -1.7474738E-01 | 1.3587681E-01 | 3.45611E-03 | -9.492077E-03 | -3.249709E-03 | 1.043515E-03 |
| 7 | -1.5331 | -3.0137019E-02 | -8.399449E-02 | 8.5327535E-02 | -1.7826828E-02 | 2.423433E-03 | -2.256524E-03 | 2.85832E-04 |
| 8 | -0.16178 | -1.6318377E-02 | 5.6384275E-02 | 2.6822757E-02 | -1.3960236E-02 | -5.43181E-03 | 2.39095E-03 | 2.15E-05 |
| 9 | -100.48 | -7.1810639E-02 | 8.3701635E-02 | -1.574063E-02 | -3.84542E-04 | 1.000907E-03 | -1.88271E-04 | -9.63E-06 |
| 10 | 9.284 | -5.60967E-02 | 2.2213862E-02 | -2.2312498E-02 | 5.806983E-03 | -1.299752E-03 | -1.2E-05 | 1.42311E-04 |
| 11 | -0.053009 | 1.0100155E-01 | -3.0870657E-02 | 2.014973E-03 | -3.66119E-04 | -3.12524E-04 | 1.10711E-04 | 3.82E-05 |
| 12 | -0.097186 | 3.0105912E-02 | -5.4351595E-02 | 2.4520795E-02 | -7.243453E-03 | 9.3605E-04 | 1.53552E-04 | -3.68E-05 |
| 13 | -0.88272 | -4.8415091E-02 | 6.558382E-03 | -4.25544E-04 | -4.27E-05 | 1.15E-05 | -7.79E-07 | 1.08E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.735 | mm | 0.0149 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.235 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
