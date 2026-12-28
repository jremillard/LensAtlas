# Miniature camera lens, 5 elements, 1.92 mm, f/2.45

- lens: US8934180B2/embodiment-4
- source: US8934180B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.92
- f_number: 2.45
- half_field_deg: 42.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 1.92 mm at f/2.45, with a half field
of 42.1 degrees.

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
- Half field: 42.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.024 | air | stop |
| 2 | 1.521 | 0.329 | 1.544 / 55.9 | element 1, asphere |
| 3 | -6.123 | 0.122 | air | asphere |
| 4 | -5.064 | 0.37 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.826 | 0.149 | air | asphere |
| 6 | -0.722 | 0.235 | 1.64 / 23.3 | element 3, asphere |
| 7 | -1.952 | 0.032 | air | asphere |
| 8 | 100 | 0.365 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.106 | 0.074 | air | asphere |
| 10 | 0.694 | 0.334 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.454 | 0.45 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.199 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.4728 | 4.8149E-02 | 0 | -1.053E+00 | 0 | 1.3498E+00 | 0 | -1.5446E+01 |
| 3 | 29.06 | -6.182E-01 | 0 | -1.4664E+00 | 0 | 2.1912E+00 | 0 | -8.8151E+00 |
| 4 | 24.74 | -7.5193E-01 | 0 | 5.5199E-01 | 0 | -1.4125E+01 | 0 | 6.0118E+01 |
| 5 | -39.524 | -1.4607E+00 | 0 | 3.4683E-01 | 0 | -9.5408E-01 | 0 | 2.7195E+00 |
| 6 | -0.97572 | -1.5128E+00 | 0 | 2.9151E+00 | 0 | -1.8138E+00 | 0 | 1.4029E+01 |
| 7 | -1.602 | -9.8828E-01 | 0 | 1.7444E+00 | 0 | -3.0619E-01 | 0 | -7.8476E-01 |
| 8 | 49.878 | 1.5259E+00 | 0 | -6.1669E+00 | 0 | 1.5651E+01 | 0 | -2.6781E+01 |
| 9 | -1.2907 | 1.7816E+00 | 0 | -2.555E+00 | 0 | 1.0092E+00 | 0 | 7.4644E-01 |
| 10 | -1.5505 | -1.0739E+00 | -4.4124E-02 | 1.5574E+00 | -5.5217E-03 | -1.9012E+00 | 2.2217E-03 | 1.349E+00 |
| 11 | -3.3057 | -3.1818E-01 | -9.1249E-02 | 4.3955E-01 | 1.921E-02 | -4.4383E-01 | -2.8865E-03 | 2.8088E-01 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | 0 | 1.5168E+00 | 0 | -7.3416E+00 | 0 | 0 |
| 3 | 0 | -1.3288E+01 | 0 | 1.3759E+01 | 0 | 0 |
| 4 | 0 | -1.5745E+02 | 0 | 1.5385E+02 | 0 | 0 |
| 5 | 0 | 8.5184E-01 | 0 | -3.1006E+00 | 0 | 0 |
| 6 | 0 | -3.3164E+01 | 0 | 2.4951E+01 | 0 | 0 |
| 7 | 0 | 1.105E+00 | 0 | -4.1576E-01 | 0 | 0 |
| 8 | 0 | 2.5028E+01 | 0 | -9.8112E+00 | 0 | 0 |
| 9 | 0 | -1.0213E+00 | 0 | 4.2213E-01 | 0 | -4.5201E-02 |
| 10 | 6.8971E-03 | -5.357E-01 | 3.6743E-03 | 1.2509E-01 | -9.1809E-04 | -1.5717E-02 |
| 11 | -5.0124E-04 | -9.9184E-02 | -2.2926E-04 | 1.724E-02 | 1.1508E-04 | -1.1121E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.92 | mm | 0.00768 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.27 | mm | 0.0182 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.05 | mm | 0.0404 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.94 | mm | 0.0155 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.01 | mm | 0.0161 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.75 | mm | 0.038 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
