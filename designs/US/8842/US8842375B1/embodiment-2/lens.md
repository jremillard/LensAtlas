# Miniature camera lens, 5 elements, 3.79 mm, f/2.07

- lens: US8842375B1/embodiment-2
- source: US8842375B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.79
- f_number: 2.07
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing system". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.79 mm at f/2.07, with a half field of
38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.308 | air | stop |
| 2 | 1.568 | 0.504 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.312 | 0.28 | air | asphere |
| 4 | 3.692 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.018 | 0.186 | air | asphere |
| 6 | 11.621 | 0.564 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.129 | 0.325 | air | asphere |
| 8 | -0.872 | 0.35 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.276 | 0.07 | air | asphere |
| 10 | 2.029 | 1.032 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.629 | 0.421 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.6885 | 1.2861E-01 | -1.7702E-02 | 1.7975E-02 | -1.717E-02 | 6.1575E-02 | -4.7702E-02 | 0 |
| 3 | -1 | -1.7103E-02 | -2.4359E-02 | 1.2102E-01 | -2.6403E-01 | 2.6879E-01 | -1.5444E-01 | 0 |
| 4 | -67.669 | -9.6841E-02 | -1.4227E-01 | 1.558E-02 | 2.3174E-01 | -4.0494E-01 | 1.7182E-01 | 0 |
| 5 | 2.4248 | -2.5451E-01 | 2.3958E-01 | -4.9091E-01 | 6.4588E-01 | -5.1095E-01 | 1.5604E-01 | 0 |
| 6 | -71.271 | -1.7605E-02 | 1.0979E-02 | 1.0634E-01 | -9.9829E-02 | 2.668E-02 | 0 | 0 |
| 7 | -2.9331 | -3.0415E-02 | -2.0334E-01 | 3.7203E-01 | -1.6032E-01 | 1.8613E-02 | 0 | 0 |
| 8 | -3.9387 | 4.393E-02 | -9.3842E-01 | 1.9744E+00 | -1.6529E+00 | 6.5448E-01 | -1.0279E-01 | 0 |
| 9 | -6.449 | -2.9246E-01 | 7.6629E-02 | 1.877E-01 | -1.232E-01 | 2.7203E-02 | -2.0698E-03 | 0 |
| 10 | -5.4019 | -4.5904E-01 | 3.7501E-01 | -2.112E-01 | 6.7326E-02 | -8.1545E-03 | -3.7682E-04 | 1.0547E-04 |
| 11 | -0.58405 | -2.3302E-01 | 1.1282E-01 | -4.6886E-02 | 1.3063E-02 | -2.3281E-03 | 2.3657E-04 | -1.0569E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79 | mm | 0.0152 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.25 | mm | 0.034 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.37 | mm | 0.059 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.36 | mm | 0.0269 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.53 | mm | 0.0522 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -152.17 | mm | 1.22 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
