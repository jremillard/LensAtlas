# Miniature camera lens, 5 elements, 2.96 mm, f/2.25

- lens: US8817385B2/embodiment-5
- source: US8817385B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.96
- f_number: 2.25
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.96 mm at f/2.25, with a
half field of 36.6 degrees.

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
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.064 | air | stop |
| 2 | 1.442 | 0.599 | 1.544 / 55.9 | element 1, asphere |
| 3 | -11.627 | 0.123 | air | asphere |
| 4 | -16.339 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.494 | 0.193 | air | asphere |
| 6 | -4.057 | 0.535 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.734 | 0.15 | air | asphere |
| 8 | -0.564 | 0.252 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.7 | 0.375 | air | asphere |
| 10 | -1.547 | 0.272 | 1.535 / 56.3 | element 5, asphere |
| 11 | 3.011 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.298 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.046836 | -2.7679E-02 | 6.9995E-02 | -6.4655E-01 | 1.1805E+00 | -7.5181E-01 | -1.452E+00 | 0 |
| 3 | -1 | -2.4837E-01 | 5.2886E-03 | -4.9691E-01 | -1.6125E-01 | 1.3401E+00 | -1.2624E+00 | 0 |
| 4 | -1 | -5.1891E-01 | 4.1284E-01 | -1.3364E+00 | 1.498E+00 | 4.296E-01 | -5.4713E-01 | 0 |
| 5 | -1 | -3.3618E-01 | 3.7315E-01 | -6.6841E-01 | 1.6637E-01 | 1.093E+00 | -9.6038E-01 | 0 |
| 6 | -1 | -1.7708E-01 | 2.1283E-01 | 2.0132E-01 | -2.8528E-01 | -1.2593E+00 | 3.3463E+00 | -2.3995E+00 |
| 7 | -0.48361 | 7.1081E-01 | -1.9612E-01 | 1.2767E-01 | 3.6527E-01 | -3.0407E-01 | 2.164E-01 | -1.449E-02 |
| 8 | -2.1154 | 7.7463E-01 | -8.5627E-01 | 7.6737E-01 | -6.4295E-01 | 2.1451E-01 | 1.9305E-01 | -1.9234E-01 |
| 9 | -2.2714 | 3.8183E-01 | -2.949E-01 | 1.8264E-01 | 4.7906E-02 | -8.3066E-02 | -4.46E-02 | 3.5534E-02 |
| 10 | -14.787 | -1.7619E-01 | 1.0374E-01 | -8.0881E-02 | 4.8812E-02 | 2.4041E-02 | -3.1124E-02 | 7.324E-03 |
| 11 | -2.6761 | -1.692E-01 | 8.645E-02 | -4.5127E-02 | 1.352E-02 | -1.1631E-03 | -5.0717E-04 | 1.0284E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.96 | mm | 0.0118 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.4 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.48 | mm | 0.0358 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.56 | mm | 0.0125 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.68 | mm | 0.133 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.87 | mm | 0.015 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated -16.3807): meniscus element, 3-decimal radii are too
  coarse (table -16.38, printed -16.68).
