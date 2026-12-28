# Miniature camera lens, 5 elements, 3.38 mm, f/2.2

- lens: US10101561B2/embodiment-1
- source: US10101561B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.38
- f_number: 2.2
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Five-piece optical imaging
lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.38 mm at f/2.2, with a half
field of 42 degrees.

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
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.21 | air |  |
| 2 | infinity | -0.21 | air | stop |
| 3 | 1.186 | 0.472 | 1.544 / 56 | element 1, asphere |
| 4 | 8.675 | 0.03 | air | asphere |
| 5 | 28.471 | 0.235 | 1.65 / 21.4 | element 2, asphere |
| 6 | 3.203 | 0.308 | air | asphere |
| 7 | 94.217 | 0.253 | 1.65 / 21.4 | element 3, asphere |
| 8 | 13.49 | 0.395 | air | asphere |
| 9 | -7.631 | 0.592 | 1.544 / 56 | element 4, asphere |
| 10 | -1.149 | 0.33 | air | asphere |
| 11 | -21.004 | 0.3 | 1.544 / 56 | element 5, asphere |
| 12 | 1.168 | 0.387 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.167 |  |
| 14 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -7.9299 | 5.625E-01 | -9.2991E-01 | 1.4921E+00 | -1.6421E+00 | 9.5937E-01 | -5.3793E-01 |
| 4 | 113.9 | -1.8825E-01 | -3.4601E-01 | 6.1631E+00 | -2.0997E+01 | 2.8648E+01 | -1.4661E+01 |
| 5 | -65.622 | -9.325E-02 | 1.9641E-01 | 4.045E+00 | -1.4988E+01 | 2.0498E+01 | -9.7457E+00 |
| 6 | 10.532 | 1.8756E-02 | 5.4618E-01 | -1.289E+00 | 3.9565E+00 | -6.9669E+00 | 5.585E+00 |
| 7 | -108.96 | -3.0017E-01 | -2.4961E-01 | 1.6143E+00 | -4.8376E+00 | 8.1772E+00 | -5.5458E+00 |
| 8 | -153.43 | -2.0768E-01 | -2.0149E-01 | 7.6873E-01 | -1.4405E+00 | 1.7082E+00 | -7.7109E-01 |
| 9 | 11.451 | 1.0672E-01 | -1.4174E-01 | -6.03E-03 | 2.4152E-02 | 5.928E-03 | -4.05E-03 |
| 10 | -6.4057 | -4.812E-02 | 2.3596E-01 | -3.5003E-01 | 2.395E-01 | -7.946E-02 | 1.0127E-02 |
| 11 | -95.351 | -1.1037E-01 | -1.967E-02 | 5.6647E-02 | -2.322E-02 | 3.862E-03 | -2.3E-04 |
| 12 | -6.4916 | -1.4379E-01 | 7.4429E-02 | -2.916E-02 | 7.202E-03 | -9.6E-04 | 5.1E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.38 | mm | 0.0135 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.459 | mm | 0.0197 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.511 | mm | 0.0441 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -23.987 | mm | 0.192 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.398 | mm | 0.0192 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.016 | mm | 0.0161 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated -5.57275), `f_element3` (calculated -24.2519): all
  low-Abbe elements print about 1% shorter focal lengths than the d-line index gives, while V=56
  elements match; consistent with computation near 546-555 nm (no wavelength stated).
