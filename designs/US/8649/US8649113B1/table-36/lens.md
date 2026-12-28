# Wide-angle lens, 5 elements, 1.33 mm, f/2.05

- lens: US8649113B1/table-36
- source: US8649113B1
- example: Table 36, TABLE-US-00036 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.33
- f_number: 2.05
- half_field_deg: 49.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 1.33 mm at f/2.05, with a
half field of 49.5 degrees.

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
- Half field: 49.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.952 | 0.386 | 1.634 / 23.8 | element 1, asphere |
| 2 | 0.559 | 0.417 | air | asphere |
| 3 | infinity | -0.026 | air | stop |
| 4 | 1.391 | 0.385 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.901 | 0.069 | air | asphere |
| 6 | -12.15 | 0.25 | 1.634 / 23.8 | element 3, asphere |
| 7 | 2.012 | 0.046 | air | asphere |
| 8 | -3.75 | 0.454 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.542 | 0.03 | air | asphere |
| 10 | 0.782 | 0.3 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.498 | 0.25 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.1 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.063 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.82723 | 3.4809E-01 | -2.8305E-01 | 2.3083E+00 | -4.5239E+00 | 5.125E+00 | 1.8237E-03 | 0 |
| 2 | -3.8536 | 3.5096E+00 | -1.0256E+01 | 8.3709E+01 | -3.17E+02 | 7.985E+02 | -2.2843E-06 | 0 |
| 4 | -8.2586 | 3.0566E-01 | -8.9168E+00 | 8.18E+01 | -4.7317E+02 | -3.3583E-06 | -2.9076E-06 | 0 |
| 5 | 16.662 | -2.8052E+00 | 4.4928E+00 | -1.8993E-01 | -3.1723E+01 | -1.7572E-06 | -2.9152E-06 | 0 |
| 6 | 7.7524 | -4.6957E+00 | 1.1208E+01 | -2.8751E+01 | 1.684E+02 | -4.2654E+02 | -2.8638E-06 | 0 |
| 7 | -38.762 | -1.2871E+00 | 3.9137E+00 | -5.7538E+00 | -3.5685E-01 | -3.1109E-03 | 0 | 0 |
| 8 | -80.092 | 7.3309E-01 | -3.1E+00 | 1.576E+01 | -5.5032E+01 | 1.0942E+02 | -9.9145E+01 | 7.0737E+00 |
| 9 | -1.9871 | -3.6917E-01 | 4.8631E-01 | 3.5242E+00 | -4.53E+00 | 3.3794E+00 | 1.3347E+01 | -2.5651E+01 |
| 10 | -0.67899 | -1.682E+00 | 2.4192E+00 | -3.384E+00 | 3.0924E+00 | -2.2849E+00 | 1.5042E+00 | -4.7737E-01 |
| 11 | -3.4102 | -8.3229E-01 | 1.4623E+00 | -2.0617E+00 | 1.8511E+00 | -1.063E+00 | 3.8111E-01 | -7.3569E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.33 | mm | 0.006 | printed | TABLE-US-00036 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.44 | mm | 0.0275 | printed | TABLE-US-00036 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.54 | mm | 0.0123 | printed | TABLE-US-00036 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.7 | mm | 0.051 | printed | TABLE-US-00036 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.11 | mm | 0.00888 | printed | TABLE-US-00036 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.04 | mm | 0.0323 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
