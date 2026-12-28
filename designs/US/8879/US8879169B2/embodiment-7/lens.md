# Miniature camera lens, 3 elements, 1.85 mm, f/3

- lens: US8879169B2/embodiment-7
- source: US8879169B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.85
- f_number: 3
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 3 elements and 6 aspheric surfaces. The focal length is 1.85 mm at f/3, with a half field of
35.4 degrees.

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
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.023 | air | stop |
| 2 | 0.754 | 0.6 | 1.53 / 55.8 | element 1, asphere |
| 3 | 28.571 | 0.15 | air | asphere |
| 4 | -0.669 | 0.18 | 1.633 / 23.4 | element 2, asphere |
| 5 | -1.076 | 0.03 | air | asphere |
| 6 | 1.308 | 0.6 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.029 | 0.2 | air | asphere |
| 8 | infinity | 0.145 | 1.517 / 64.2 |  |
| 9 | infinity | 0.05 | air |  |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.059 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -12.609 | 3.3977E+00 | -2.4662E+01 | 1.5043E+02 | -4.4466E+02 | -7.8028E+01 | 0 |
| 3 | 0 | 2.9918E-01 | -1.3755E+01 | 5.3979E+01 | -3.1441E+02 | 5.5494E+02 | 0 |
| 4 | 0.18291 | 4.0789E+00 | -3.9511E+01 | 1.9206E+02 | -7.0922E+02 | 8.8324E+02 | 0 |
| 5 | -9.5849 | -2.3312E-01 | 2.0008E+00 | -1.8627E+01 | 1.7973E+02 | -3.5535E+02 | 0 |
| 6 | -40.148 | -1.6238E+00 | 3.2805E+00 | -1.6186E+00 | -1.0272E-01 | -4.524E-01 | -1.989E+00 |
| 7 | -10.257 | -4.4915E-01 | 5.7265E-01 | -4.699E-01 | 2.6699E-03 | 2.4833E-01 | -1.3839E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.85 | mm | 0.0074 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.45 | mm | 0.0116 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.38 | mm | 0.027 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -36.73 | mm | 0.294 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
