# Miniature camera lens, 2 elements, 3.66 mm, f/2.8

- lens: US9019631B2/embodiment-8
- source: US9019631B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.66
- f_number: 2.8
- half_field_deg: 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens assembly". It
has 2 elements and 4 aspheric surfaces. The focal length is 3.66 mm at f/2.8, with a half field of
24.3 degrees.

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
- Half field: 24.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.212 | air | stop |
| 2 | 1.033 | 0.619 | 1.632 / 63.8 | element 1, asphere |
| 3 | 2.458 | 0.695 | air | asphere |
| 4 | -2.335 | 1.485 | 1.65 / 21.4 | element 2, asphere |
| 5 | 19.508 | 0.3 | air | asphere |
| 6 | infinity | 0.3 | 1.517 / 64.2 |  |
| 7 | infinity | 0.354 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.51544 | 3.1103E-02 | 3.2948E-01 | -1.4653E+00 | 3.4686E+00 | -2.9986E+00 | 0 |
| 3 | -1 | 5.3334E-02 | -1.9822E-01 | 9.3872E-01 | -2.0621E+00 | 7.943E-01 | 0 |
| 4 | 4.425 | -3.8492E-01 | 9.3054E-01 | -1.0576E+01 | 3.6352E+01 | -5.6645E+01 | 0 |
| 5 | 11.645 | -8.8844E-02 | 6.9306E-02 | -7.7677E-02 | 4.2837E-02 | -1.3447E-02 | 1.8681E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66 | mm | 0.0146 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.41 | mm | 0.0193 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.13 | mm | 0.025 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
