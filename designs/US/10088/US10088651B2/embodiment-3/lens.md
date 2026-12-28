# Miniature camera lens, 4 elements, 1.047 mm, f/1.6

- lens: US10088651B2/embodiment-3
- source: US10088651B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.047
- f_number: 1.6
- half_field_deg: 44.01
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.047 mm at
f/1.6, with a half field of 44.01 degrees.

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
- Half field: 44.0113 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.015 | air | stop |
| 2 | 0.7903091 | 0.229 | 1.545 / 55.96 | element 1, asphere |
| 3 | 6.47327343 | -0.01 | air | asphere |
| 4 | infinity | 0.074 | air |  |
| 5 | 4.11037422 | 0.172 | 1.642 / 22.46 | element 2, asphere |
| 6 | 2.481699252 | 0.06 | air | asphere |
| 7 | -1.021931876 | 0.354 | 1.545 / 55.96 | element 3, asphere |
| 8 | -0.294778644 | 0.031 | air | asphere |
| 9 | 1.455554222 | 0.187 | 1.642 / 22.46 | element 4, asphere |
| 10 | 0.374051846 | 0.167 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.13 |  |
| 12 | infinity | 0.185 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.9943587 | -8.777263E-01 | 1.20063E+01 | -3.230222E+02 | 3.257668E+03 | -1.436704E+04 | 0 | 0 |
| 3 | 0.0000000006783256 | -1.192356E+00 | -3.502076E+01 | 3.846664E+02 | -2.171244E+03 | 2.776313E+03 | 0 | 0 |
| 5 | -0.0000001349502 | -2.818134E+00 | 2.217158E-01 | -8.473413E+02 | 1.582412E+04 | -1.149154E+05 | 2.992026E+05 | 0 |
| 6 | 0.0000001598331 | 2.615176E+00 | -4.101508E+01 | 2.349663E+02 | -4.484618E+02 | -2.175237E+03 | 7.7957E+03 | 0 |
| 7 | -2.415964 | 6.16199E+00 | -1.527974E+01 | -6.40957E+02 | 1.040569E+04 | -7.532837E+04 | 2.654686E+05 | -3.64344E+05 |
| 8 | -6.1886 | -5.725791E+00 | 2.205151E+02 | -5.878439E+03 | 8.969797E+04 | -8.39201E+05 | 4.929305E+06 | -1.774634E+07 |
| 9 | -22.77155 | 1.138356E+01 | -2.16486E+02 | 2.109969E+03 | -1.361432E+04 | 6.018503E+04 | -1.81649E+05 | 3.571159E+05 |
| 10 | -0.8056962 | -5.649359E+00 | 1.184225E+01 | -1.980304E+01 | 6.485162E+01 | -4.168895E+02 | 1.462712E+03 | -2.701704E+03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 3.579891E+07 | -3.094006E+07 |
| 9 | -4.090689E+05 | 2.056724E+05 |
| 10 | 2.562386E+03 | -9.943657E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.04677 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.626 | mm | 0.013 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.089 | mm | 0.0807 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.648 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.834 | mm | 0.00667 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element2` (calculated -10.1759), `f_element4` (calculated -0.841003):
  printed focal lengths are computed at the 555 nm reference wavelength; the table's low-Abbe index
  is a d-line value.
