# Miniature camera lens, 4 elements, 2.1 mm, f/2.08

- lens: US8508863B2/embodiment-1
- source: US8508863B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- f_number: 2.08
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 2.1 mm at f/2.08, with a half field of 37.5
degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.09004 | 0.429 | 1.544 / 55.9 | element 1, asphere |
| 2 | -4.2193 | -0.052 | air | asphere |
| 3 | infinity | 0.404 | air | stop |
| 4 | -3.9103 | 0.235 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.9883 | 0.122 | air | asphere |
| 6 | -1.85391 | 0.576 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.59166 | 0.03 | air | asphere |
| 8 | 0.86325 | 0.3 | 1.53 / 55.8 | element 4, asphere |
| 9 | 0.47055 | 0.6 | air | asphere |
| 10 | infinity | 0.21 | 1.516 / 64.1 |  |
| 11 | infinity | 0.412 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.59683 | -1.01741E-01 | -3.92792E-01 | 4.45851E-01 | -1.79802E+00 | 0 | 0 | 0 |
| 2 | -60.6689 | -4.4668E-01 | 1.05167E-01 | -1.15326E+00 | 1.86827E+00 | 0 | 0 | 0 |
| 4 | 0.999768 | -9.06257E-01 | 1.88816E-01 | 4.87421E-01 | -2.36613E-01 | 3.47449E+00 | 0 | 0 |
| 5 | -90 | -3.01885E-01 | -1.13202E-01 | 1.76693E-01 | 0 | 0 | 0 | 0 |
| 6 | 4.12616 | 7.81286E-01 | -3.84511E+00 | 1.87228E+01 | -6.38364E+01 | 1.34041E+02 | -1.4872E+02 | 6.77491E+01 |
| 7 | -3.99144 | -8.42936E-01 | 1.72697E+00 | -2.13582E+00 | -4.15782E-01 | 4.66286E+00 | -2.78042E+00 | -3.45853E-01 |
| 8 | -5.95483 | -1.56548E-01 | 1.26107E-01 | -1.29509E-01 | 1.36244E-01 | -8.41948E-02 | 2.49831E-02 | -2.71692E-03 |
| 9 | -3.83631 | -2.05742E-01 | 1.87654E-01 | -1.49695E-01 | 7.64449E-02 | -1.92609E-02 | 3.4736E-04 | 4.89946E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.05 | mm | 0.0244 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.38 | mm | 0.011 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.65 | mm | 0.0212 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
