# Miniature camera lens, 4 elements, 1.85 mm, f/1.8

- lens: US8730590B1/embodiment-5
- source: US8730590B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.85
- f_number: 1.8
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.85 mm at f/1.8, with a half field
of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.283 | 0.543 | 1.544 | element 1, asphere |
| 2 | 3.421 | 0.137 | air | asphere |
| 3 | infinity | 0.121 | air | stop |
| 4 | -3.387 | 0.375 | 1.544 | element 2, asphere |
| 5 | -1.878 | 0.197 | air | asphere |
| 6 | -0.77 | 0.435 | 1.544 | element 3, asphere |
| 7 | -0.739 | 0.03 | air | asphere |
| 8 | 0.759 | 0.387 | 1.544 | element 4, asphere |
| 9 | 0.68 | 0.5 | air | asphere |
| 10 | infinity | 0.2 | 1.517 |  |
| 11 | infinity | 0.217 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.0234 | 3.429E-01 | -1.0413E-01 | -7.4084E-02 | 8.5154E-01 | -7.502E-01 | 0 | 0 |
| 2 | -67.6 | 3.4152E-01 | -7.4287E-01 | 2.9089E+00 | -1.0357E+01 | 1.1999E+01 | 0 | 0 |
| 4 | -1 | -4.0741E-01 | 7.8106E-01 | -1.5564E+01 | 8.6938E+01 | -2.3578E+02 | 0 | 0 |
| 5 | 2.6639 | -2.1095E-02 | -2.1451E+00 | 6.2579E+00 | -8.1263E+00 | -2.7365E+00 | 0 | 0 |
| 6 | -10.211 | -1.3561E+00 | 2.4494E+00 | -1.5126E+01 | 3.9498E+01 | -2.8194E+01 | 0 | 0 |
| 7 | -0.25145 | -1.5788E-01 | -5.3703E-02 | 1.5635E+00 | -5.3046E+00 | 7.1559E+00 | 0 | 0 |
| 8 | -7.1175 | 3.8403E-01 | -3.1356E+00 | 8.3962E+00 | -1.2305E+01 | 1.0317E+01 | -4.6479E+00 | 8.6823E-01 |
| 9 | -1.3137 | -7.5928E-01 | 3.398E-01 | 7.312E-01 | -1.4883E+00 | 1.1655E+00 | -4.3931E-01 | 6.5238E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.85 | mm | 0.0074 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.46 | mm | 0.0277 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.13 | mm | 0.057 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.66 | mm | 0.0453 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 16.55 | mm | 0.132 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, Abbe numbers, wavelength.
- The table prints no Abbe numbers; its last column is the focal length of each lens element.
