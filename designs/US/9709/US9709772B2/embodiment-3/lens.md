# Miniature camera lens, 3 elements, 2.89 mm, f/2

- lens: US9709772B2/embodiment-3
- source: US9709772B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.89
- f_number: 2
- half_field_deg: 37.77
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 2.89 mm at
f/2, with a half field of 37.77 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.774 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05562 | air | stop |
| 2 | 1.94827 | 1.04553 | 1.544 / 56.09 | element 1, asphere |
| 3 | -2.77382 | 0.44058 | air | asphere |
| 4 | -0.48591 | 0.22683 | 1.642 / 22.46 | element 2, asphere |
| 5 | -0.86286 | 0.025 | air | asphere |
| 6 | 1.28374 | 1.25802 | 1.544 / 56.09 | element 3, asphere |
| 7 | 3.2206 | 0.14841 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.13 |  |
| 9 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.5320008 | -3.794593E-02 | -1.000084E-01 | 2.538634E-01 | -5.603208E-01 | 3.047353E-01 | 0 | 0 |
| 3 | -21.01338 | -2.814876E-01 | 3.104407E-01 | -1.947994E+00 | 6.743885E+00 | -1.253974E+01 | 1.348572E+01 | -8.451553E+00 |
| 4 | -1.698864 | 1.16352E+00 | -6.985543E+00 | 2.599786E+01 | -5.536522E+01 | 7.308179E+01 | -6.141638E+01 | 3.220641E+01 |
| 5 | -3.307848 | 9.972548E-02 | -8.875827E-01 | 2.20803E+00 | 3.494286E+00 | -1.92667E+01 | 3.231738E+01 | -2.855493E+01 |
| 6 | -0.881253 | -9.218401E-01 | 2.344987E+00 | -6.55307E+00 | 1.461331E+01 | -2.299762E+01 | 2.409654E+01 | -1.594975E+01 |
| 7 | -6.25292 | -5.377781E-02 | 6.903268E-02 | -2.007965E-01 | 2.644627E-01 | -1.946507E-01 | 8.578779E-02 | -2.258594E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 2.861288E+00 | -4.028677E-01 |
| 4 | -9.648076E+00 | 1.261637E+00 |
| 5 | 1.354546E+01 | -2.731459E+00 |
| 6 | 6.029039E+00 | -9.938363E-01 |
| 7 | 3.280813E-03 | -2.027371E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.89 | mm | 0.0116 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.275 | mm | 0.0182 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.25 | mm | 0.018 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.181 | mm | 0.0254 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
