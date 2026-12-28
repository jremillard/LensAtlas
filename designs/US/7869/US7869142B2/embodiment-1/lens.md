# Miniature camera lens, 4 elements, 4.91 mm, f/2.8

- lens: US7869142B2/embodiment-1
- source: US7869142B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.91
- f_number: 2.8
- half_field_deg: 30.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for
taking image". It has 4 elements and 8 aspheric surfaces. The focal length is 4.91 mm at f/2.8, with
a half field of 30.3 degrees.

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
- Half field: 30.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.122 | air | stop |
| 2 | 2.01425 | 0.721 | 1.544 / 55.9 | element 1, asphere |
| 3 | -18.7648 | 0.1 | air | asphere |
| 4 | -46.867 | 0.55 | 1.632 / 23.4 | element 2, asphere |
| 5 | 4.6977 | 0.937 | air | asphere |
| 6 | -2.09486 | 0.556 | 1.53 / 55.8 | element 3, asphere |
| 7 | -2.37611 | 0.07 | air | asphere |
| 8 | 1.8593 | 0.972 | 1.53 / 55.8 | element 4, asphere |
| 9 | 1.57766 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.3 | air |  |
| 12 | infinity | 0.4 | 1.517 / 64.2 |  |
| 13 | infinity | 0.222 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.330366 | 2.36612E-03 | -7.9439E-03 | 5.85432E-03 | -1.46194E-02 | 0 | 0 | 0 |
| 3 | 0 | -2.84867E-02 | -6.21274E-02 | 1.69169E-02 | 4.86453E-03 | 0 | 0 | 0 |
| 4 | 0 | -2.51581E-02 | -8.36319E-02 | 5.12692E-02 | 7.42605E-03 | 0 | 0 | 0 |
| 5 | -7.95134 | 2.26805E-02 | -4.03089E-02 | 2.60131E-02 | 0 | 0 | 0 | 0 |
| 6 | -23.2345 | -1.8047E-02 | -4.50186E-02 | 1.94015E-02 | -6.14233E-03 | 5.50753E-04 | -3.37428E-03 | 1.18522E-03 |
| 7 | 0.16311 | -9.67362E-03 | 4.17954E-04 | 2.0695E-03 | -8.06192E-04 | 5.48087E-04 | 2.20343E-04 | -6.19409E-05 |
| 8 | -12.7549 | -9.84532E-02 | 1.43874E-02 | 1.29109E-03 | -2.841E-04 | -2.05975E-05 | -1.24354E-05 | 2.76072E-06 |
| 9 | -6.11314 | -5.41341E-02 | 9.9304E-03 | -1.57739E-03 | 7.15239E-05 | 8.24324E-06 | -2.55392E-07 | -1.35298E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.91 | mm | 0.0196 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.38 | mm | 0.027 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.73 | mm | 0.0538 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -105.94 | mm | 0.848 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 100.55 | mm | 0.804 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
