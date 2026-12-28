# Miniature camera lens, 4 elements, 1.989 mm, f/2

- lens: US9817211B2/embodiment-3
- source: US9817211B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.989
- f_number: 2
- half_field_deg: 43.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Optical lens system with a
wide field of view". It has 4 elements and 8 aspheric surfaces. The focal length is 1.989 mm at f/2,
with a half field of 43.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.065 | air |  |
| 2 | infinity | -0.065 | air | stop |
| 3 | 1.286 | 0.514 | 1.535 / 56 | element 1, asphere |
| 4 | -5.877 | 0.221 | air | asphere |
| 5 | -1.394 | 0.216 | 1.634 / 23.9 | element 2, asphere |
| 6 | -10.449 | 0.05 | air | asphere |
| 7 | -2.825 | 0.553 | 1.544 / 56 | element 3, asphere |
| 8 | -0.507 | 0.028 | air | asphere |
| 9 | 1.49 | 0.312 | 1.535 / 56 | element 4, asphere |
| 10 | 0.45 | 0.415 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.167 |  |
| 12 | infinity | 0.381 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -1.3638 | -1.324E-02 | 4.7416E-02 | -4.9746E+00 | 2.3934E+01 | -4.9983E+01 | 0 |
| 4 | 33.214 | -5.7987E-01 | 3.892E-01 | -5.6766E+00 | 1.4216E+01 | -1.3355E+01 | 0 |
| 5 | 0.65396 | -1.2123E+00 | 4.8624E-01 | 6.1081E+00 | -9.301E+00 | 6.8476E+00 | 0 |
| 6 | 200 | -6.3547E-01 | 1.6854E+00 | -1.3519E+00 | 1.8098E-01 | 1.3561E-01 | 0 |
| 7 | 13.359 | 3.1843E-01 | 3.0659E-01 | -2.3347E+00 | 4.7857E+00 | -3.681E+00 | 0 |
| 8 | -2.5115 | 1.4102E-02 | 4.8304E-02 | -7.16E-01 | 1.8764E+00 | -9.4558E-01 | 0 |
| 9 | -80.084 | 9.2864E-02 | -7.2466E-01 | 8.1429E-01 | -3.5767E-01 | 5.7214E-02 | 0 |
| 10 | -5.7195 | -2.0165E-01 | 1.2199E-01 | -9.911E-02 | 5.6611E-02 | -1.85E-02 | 2.513E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.989 | mm | 0.00796 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.015 | mm | 0.0161 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.536 | mm | 0.0203 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.043 | mm | 0.00834 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.34 | mm | 0.0107 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -2.56093): the printed focal length is evidently
  computed at a green reference wavelength (555 nm) while the table's indices are d-line values;
  shifting n of this high-dispersion lens reproduces it.
