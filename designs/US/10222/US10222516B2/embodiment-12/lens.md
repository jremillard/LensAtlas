# Miniature camera lens, 5 elements, 3.21 mm, f/2.26

- lens: US10222516B2/embodiment-12
- source: US10222516B2
- example: Embodiment 12, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.21
- f_number: 2.26
- half_field_deg: 41.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Light blocking sheet, light
blocking element, optical element, imaging lens assembly and lens module". It has 5 elements and 10
aspheric surfaces. The focal length is 3.21 mm at f/2.26, with a half field of 41.9 degrees.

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
- Half field: 41.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.204 | air | stop |
| 2 | 1.24 | 0.397 | 1.544 / 56 | element 1, asphere |
| 3 | 6.319 | 0.058 | air | asphere |
| 4 | 8.006 | 0.205 | 1.66 / 20.4 | element 2, asphere |
| 5 | 2.902 | 0.316 | air | asphere |
| 6 | -45.91 | 0.22 | 1.584 / 28.2 | element 3, asphere |
| 7 | 19.22 | 0.459 | air | asphere |
| 8 | -151.755 | 0.454 | 1.544 / 56 | element 4, asphere |
| 9 | -1.111 | 0.379 | air | asphere |
| 10 | -4.014 | 0.27 | 1.535 / 55.8 | element 5, asphere |
| 11 | 1.241 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.364076 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1892 | 5.3844E-02 | 3.9507E-02 | 1.0139E-02 | -1.2543E+00 | 3.0469E+00 | -2.9374E+00 | 0 |
| 3 | -74.533 | -2.2876E-01 | 2.5833E-01 | 9.2638E-01 | -3.8637E+00 | 4.2028E+00 | -1.7636E+00 | 0 |
| 4 | -35.502 | -2.7687E-01 | 1.0106E+00 | -3.0991E-01 | -1.5949E+00 | 1.5374E+00 | 0 | 0 |
| 5 | -0.6839 | -1.127E-01 | 9.8473E-01 | -1.5074E+00 | 2.4607E+00 | -1.7457E+00 | 0 | 0 |
| 6 | -99 | -5.1592E-01 | -7.6463E-02 | 1.5587E+00 | -5.357E+00 | 1.1053E+01 | -7.358E+00 | 0 |
| 7 | 20 | -4.1502E-01 | -2.1763E-02 | 7.5187E-01 | -2.1216E+00 | 3.4616E+00 | -1.7985E+00 | 0 |
| 8 | -99 | 8.1247E-02 | -2.28E-03 | -6.7899E-02 | 5.5796E-02 | -2.1596E-02 | 3.1616E-03 | 0 |
| 9 | -6.1922 | -8.1004E-02 | 3.7567E-01 | -3.2979E-01 | 1.4296E-01 | -3.5043E-02 | 4.6568E-03 | -2.6576E-04 |
| 10 | -1.7372 | -1.5573E-01 | 8.8124E-02 | -3.4093E-03 | -7.8992E-03 | 2.3075E-03 | -2.5855E-04 | 1.0377E-05 |
| 11 | -9.0461 | -1.4612E-01 | 9.1062E-02 | -4.3716E-02 | 1.4609E-02 | -3.2094E-03 | 3.9649E-04 | -2.0122E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.21 | mm | 0.0128 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.76 | mm | 0.0221 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.01 | mm | 0.0561 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -23.16 | mm | 0.185 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.06 | mm | 0.0165 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.74 | mm | 0.0139 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
