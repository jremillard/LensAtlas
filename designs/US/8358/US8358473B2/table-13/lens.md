# Miniature camera lens, 4 elements, 3.13 mm, f/2.92

- lens: US8358473B2/table-13
- source: US8358473B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.13
- f_number: 2.92
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens for image pickup". It
has 4 elements and 8 aspheric surfaces. The focal length is 3.13 mm at f/2.92, with a half field of
36.1 degrees.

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
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.50479 | 0.392 | 1.544 / 55.9 | element 1, asphere |
| 2 | -15.4633 | 0 | air | asphere |
| 3 | infinity | 0.095 | air | stop |
| 4 | 3.0022 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.40773 | 0.498 | air | asphere |
| 6 | -2.01607 | 0.518 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.68636 | 0.504 | air | asphere |
| 8 | 0.89813 | 0.461 | 1.535 / 56.3 | element 4, asphere |
| 9 | 0.78276 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.272 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.577288 | -2.86605E-03 | -7.40912E-02 | 1.08651E-01 | -5.33183E-01 | 0 | 0 |
| 2 | -77.1819 | -4.84015E-02 | -2.04905E-02 | -4.65126E-01 | 3.69782E-01 | 0 | 0 |
| 4 | -20.7552 | 1.7087E-02 | 1.24401E-02 | -2.16253E-01 | 1.59852E-01 | 0 | 0 |
| 5 | 2.52529 | -1.84313E-01 | 1.80039E-01 | -1.06982E+00 | 2.16711E+00 | -3.10136E+00 | 0 |
| 6 | -1.01966 | -2.76894E-01 | 1.70832E-01 | -5.55414E-01 | 2.84243E-01 | 8.72022E-01 | 0 |
| 7 | -0.00170971 | -4.92814E-01 | 7.62946E-01 | -9.98371E-01 | 5.27915E-01 | 0 | 0 |
| 8 | -4.16589 | -2.62394E-01 | 1.15773E-01 | -2.10067E-02 | 2.54852E-05 | 6.07347E-04 | -6.41574E-05 |
| 9 | -3.65374 | -1.6566E-01 | 7.15984E-02 | -2.60721E-02 | 6.44296E-03 | -1.04292E-03 | 8.9379E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.13 | mm | 0.0125 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.54 | mm | 0.0203 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.33 | mm | 0.0346 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.2 | mm | 0.0976 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 29.08 | mm | 0.233 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
