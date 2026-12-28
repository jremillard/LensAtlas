# Miniature camera lens, 5 elements, 2.2 mm, f/2.2

- lens: US8736984B1/embodiment-1
- source: US8736984B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.2
- f_number: 2.2
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.2 mm at f/2.2, with a
half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.113 | air | stop |
| 2 | 1.101 | 0.478 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.121 | 0.083 | air | asphere |
| 4 | 1.864 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.515 | 0.216 | air | asphere |
| 6 | -2.71 | 0.407 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.533 | 0.05 | air | asphere |
| 8 | -0.505 | 0.23 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.691 | 0.035 | air | asphere |
| 10 | 1.27 | 0.314 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.526 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.068185 | -3.4942E-02 | 1.5608E-01 | -1.8348E+00 | 6.6883E+00 | -1.2813E+01 | -1.4193E+00 | 0 |
| 3 | -11.071 | -7.1038E-01 | -1.8705E-01 | -4.302E-01 | -2.5792E+00 | 5.9571E+00 | -1.0239E+01 | 0 |
| 4 | 1.1437 | -1.1115E+00 | -1.2533E+00 | 7.1371E-01 | -2.801E+00 | 1.4036E+01 | -1.7379E+01 | 0 |
| 5 | -3.5935 | -2.7888E-01 | -8.3379E-01 | 5.1713E-01 | 1.1645E+01 | -4.1108E+01 | 3.137E+01 | 0 |
| 6 | 9.6653 | -1.8867E-01 | -8.4245E-01 | 7.0788E+00 | -6.1104E+00 | -1.558E+01 | 3.826E+01 | -5.5416E+01 |
| 7 | -2.4832 | -7.4586E-02 | -8.8073E-01 | 3.4875E+00 | -3.9241E+00 | 6.425E+00 | -3.4349E+00 | 0 |
| 8 | -4.2013 | 5.4092E-01 | -1.0471E+00 | 4.4973E+00 | -1.7842E+01 | 3.6768E+01 | -4.053E+01 | 1.8901E+01 |
| 9 | -7.0608 | -1.7113E-01 | 1.7708E+00 | -5.3102E+00 | 8.9472E+00 | -8.2463E+00 | 3.7361E+00 | -6.5689E-01 |
| 10 | -10.985 | -1.4831E+00 | 3.912E+00 | -7.8928E+00 | 1.0971E+01 | -8.9551E+00 | 3.8499E+00 | -6.7661E-01 |
| 11 | -5.3251 | -7.0198E-01 | 1.3104E+00 | -2.0019E+00 | 2.0475E+00 | -1.3225E+00 | 4.8229E-01 | -7.4214E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.89 | mm | 0.0231 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.31 | mm | 0.138 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.15 | mm | 0.0092 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.65 | mm | 0.0452 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.94 | mm | 0.0155 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
