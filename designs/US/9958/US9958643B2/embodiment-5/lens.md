# Miniature camera lens, 4 elements, 1.329 mm, f/2

- lens: US9958643B2/embodiment-5
- source: US9958643B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.329
- f_number: 2
- half_field_deg: 37.51
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.329 mm at
f/2, with a half field of 37.51 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.512 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.764838324 | 0.175 | 1.584 / 29.88 | element 1, asphere |
| 2 | 0.729251375 | 0.105 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 0.770395463 | 0.297 | 1.545 / 55.96 | element 2, asphere |
| 5 | -3.142770862 | 0.142 | air | asphere |
| 6 | -0.364018853 | 0.175 | 1.642 / 22.46 | element 3, asphere |
| 7 | -0.411367225 | 0.05 | air | asphere |
| 8 | 0.704534047 | 0.175 | 1.642 / 22.46 | element 4, asphere |
| 9 | 0.566378176 | 0.133 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.13 |  |
| 11 | infinity | 0.426 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -15.56135 | 4.702703E+00 | -1.160799E+02 | 2.832783E+03 | -4.795248E+04 | 5.01752E+05 | -3.109684E+06 | 1.043435E+07 |
| 2 | -32.80664 | 7.815202E+00 | -1.393947E+02 | 2.293905E+02 | 4.713187E+04 | -1.090364E+06 | 1.139193E+07 | -5.906522E+07 |
| 4 | -0.3827055 | -7.484692E-01 | -3.722463E+01 | 1.632621E+03 | -5.067966E+04 | 8.450075E+05 | -8.139072E+06 | 4.116555E+07 |
| 5 | -26.44155 | -1.194821E+00 | -5.746811E+01 | 1.097333E+03 | -2.273134E+04 | 2.609284E+05 | -1.526369E+06 | 4.236962E+06 |
| 6 | -0.9330802 | 2.840791E-01 | 2.103726E+01 | -1.663331E+03 | 3.161881E+04 | -2.054994E+05 | 2.733846E+05 | 2.190178E+06 |
| 7 | -1.025218 | -4.611834E+00 | 1.376837E+02 | -1.900876E+03 | 1.231873E+04 | 2.342849E+04 | -6.727018E+05 | 2.990921E+06 |
| 8 | -36.02467 | -2.350703E+00 | 1.381331E+01 | -2.230149E+02 | 1.983758E+03 | -7.402581E+03 | -2.462934E+03 | 9.002743E+04 |
| 9 | -10.30472 | -2.912683E+00 | 1.830157E+01 | -1.401876E+02 | 7.950709E+02 | -2.878355E+03 | 6.062118E+03 | -6.575243E+03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.459442E+07 | 1.874596E+01 |
| 2 | 1.229646E+08 | 0 |
| 4 | -8.582584E+07 | 0 |
| 5 | -4.104192E+06 | 0 |
| 6 | -6.82218E+06 | 0 |
| 7 | -4.349295E+06 | 0 |
| 8 | -1.771508E+05 | 0 |
| 9 | 2.609779E+03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.329 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 32.549 | mm | 0.26 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.164 | mm | 0.00931 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.785 | mm | 0.0863 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.882 | mm | 0.0711 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element1` (calculated 33.0093): very weak meniscus element, so the small
  index difference (patent at 555 nm, printed d-line index) changes its focal length strongly.
- **Doubtful value** `f_element3` (calculated 11.0679): patent's element focal length is at the 555
  nm reference; the printed index 1.642 is the d-line value.
