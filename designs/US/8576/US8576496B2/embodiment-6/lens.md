# Miniature camera lens, 2 elements, 2.94 mm, f/2.8

- lens: US8576496B2/embodiment-6
- source: US8576496B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.94
- f_number: 2.8
- half_field_deg: 29.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Imaging lens system". It has 2
elements and 4 aspheric surfaces. The focal length is 2.94 mm at f/2.8, with a half field of 29.3
degrees.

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
- Half field: 29.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.061 | air | stop |
| 2 | 1.325 | 1.117 | 1.544 / 55.9 | element 1, asphere |
| 3 | -5.516 | 0.503 | air | asphere |
| 4 | -2.815 | 0.949 | 1.64 / 23.3 | element 2, asphere |
| 5 | 4.542 | 0.3 | air | asphere |
| 6 | infinity | 0.3 | 1.517 / 64.2 |  |
| 7 | infinity | 0.269 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.41417 | -1.8979E-01 | 1.9255E+00 | -1.2333E+01 | 3.7331E+01 | -4.4782E+01 | 0 |
| 3 | 4.4062 | -2.5535E-01 | 1.5954E-01 | -1.7513E+00 | 2.5579E+00 | -1.5103E+00 | 0 |
| 4 | -1 | -5.7973E-01 | -1.7336E+00 | 1.1642E+01 | -5.2907E+01 | 9.7114E+01 | -8.8882E+01 |
| 5 | -13.814 | -2.0125E-01 | 1.516E-01 | -1.8667E-01 | 1.3224E-01 | -5.6527E-02 | 1.1496E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.94 | mm | 0.0118 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.08 | mm | 0.0166 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.59 | mm | 0.0207 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
