# Telephoto lens, 4 elements, 12.1 mm, f/3.54

- lens: US11940597B2/embodiment-5
- source: US11940597B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: telephoto lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.1
- f_number: 3.54
- half_field_deg: 9.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens system,
imaging apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 12.1 mm at f/3.54, with a half field of 9.5 degrees.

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
- Half field: 9.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.593 | air | stop |
| 2 | 2.756 | 1.7 | 1.545 / 56.1 | element 1, asphere |
| 3 | 100 | 0.129 | air | asphere |
| 4 | -100 | 0.79 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.322 | 0.31 | air | asphere |
| 6 | infinity | 1.172 | air |  |
| 7 | 4.034 | 0.981 | 1.66 / 20.4 | element 3, asphere |
| 8 | 6.007 | 0.21 | air | asphere |
| 9 | infinity | 0.194 | air |  |
| 10 | -6.573 | 0.649 | 1.544 / 56 | element 4, asphere |
| 11 | -12.697 | 4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.909 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.15689 | -6.815E-04 | -1.4168E-04 | 9.698E-05 | -2.5282E-05 | 2.9856E-06 | 3.6815E-07 | 0 |
| 3 | 0 | 1.0706E-02 | -9.5208E-03 | 1.5128E-02 | -1.1799E-02 | 5.1041E-03 | -1.1607E-03 | 1.1188E-04 |
| 4 | 0 | 8.3545E-03 | -1.1302E-02 | 1.8527E-02 | -1.5847E-02 | 7.4184E-03 | -1.8165E-03 | 1.8447E-04 |
| 5 | 1.8156 | 2.5211E-04 | -3.7217E-03 | 6.6058E-03 | -5.9111E-03 | 1.9231E-03 | 2.1159E-04 | -1.787E-04 |
| 7 | 0 | 8.3513E-03 | -3.6837E-04 | 2.2584E-03 | -3.0237E-03 | 1.8103E-03 | -5.7741E-04 | 8.169E-05 |
| 8 | 0 | 1.5231E-02 | 1.6132E-03 | 1.0388E-03 | 5.5471E-03 | -1.1114E-02 | 6.9069E-03 | -1.4873E-03 |
| 10 | 0 | -2.1471E-02 | 2.0843E-03 | -7.8798E-03 | 2.2036E-02 | -2.7074E-02 | 1.4306E-02 | -2.831E-03 |
| 11 | 0 | -1.9936E-02 | 1.0817E-03 | -2.225E-03 | 3.4829E-03 | -3.3634E-03 | 1.4594E-03 | -2.3515E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.1 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.17 | mm | 0.0414 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.02 | mm | 0.0402 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.54 | mm | 0.124 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -26.02 | mm | 0.208 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- Table 10 prints A4 of surface 10 with a comma ('-2,1471E-02'), read as -2.1471E-02.
