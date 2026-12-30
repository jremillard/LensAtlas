# Miniature camera lens, 5 elements, 4.94 mm, f/2.45

- lens: US8345358B2/embodiment-7
- source: US8345358B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.94
- f_number: 2.45
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largen Precision Co., Ltd. from the patent "Image-capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.94 mm at f/2.45, with a
half field of 35.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.9891 | 0.5 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.40223 | 1.494 | air | asphere |
| 3 | 5.616 | 2.23 | 1.634 / 23.8 | element 2, asphere |
| 4 | 24.0792 | 0.035 | air | asphere |
| 5 | infinity | -0.005 | air | stop |
| 6 | 6.5303 | 3 | 1.535 / 56.3 | element 3, asphere |
| 7 | -2.99853 | -0.245 | air | asphere |
| 8 | infinity | 0.397 | air |  |
| 9 | -3.8158 | 0.3 | 1.634 / 23.8 | element 4, asphere |
| 10 | 6.5796 | 0.882 | air | asphere |
| 11 | 5.0106 | 3 | 1.544 / 55.9 | element 5, asphere |
| 12 | -4.9001 | 4 | air | asphere |
| 13 | infinity | 0.3 | 1.516 / 64.1 |  |
| 14 | infinity | 2.849 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -2.81699 | -8.38848E-03 | 6.50289E-04 | -1.95971E-05 | 0 | 0 |
| 2 | -0.799108 | -3.98687E-03 | -6.98718E-04 | -1.01062E-04 | 5.42089E-05 | -1.88383E-07 |
| 3 | 4.02921 | 2.11172E-03 | -6.40156E-04 | 1.54584E-04 | -1.62189E-05 | 0 |
| 4 | 42.2417 | -1.57199E-02 | 8.5015E-03 | -2.17998E-04 | -4.37722E-04 | -2.37402E-13 |
| 6 | -79.4408 | 9.74631E-03 | -5.18712E-03 | 4.7637E-03 | -1.31052E-03 | -2.49024E-13 |
| 7 | -7.25028 | 3.54863E-03 | -1.07124E-02 | 1.42456E-03 | -6.58582E-05 | -1.1531E-06 |
| 9 | -11.385 | 7.77099E-03 | -1.35244E-02 | 1.92033E-03 | -1.67746E-04 | -8.528E-13 |
| 10 | -46.701 | 1.04391E-02 | -6.40507E-03 | 1.61191E-03 | -2.25502E-04 | 1.32289E-05 |
| 11 | -11.7351 | 2.57142E-03 | -5.98586E-05 | 1.3589E-05 | -4.31544E-07 | 0 |
| 12 | -3.13327 | -1.03347E-03 | 1.64829E-04 | 2.14296E-07 | 9.49148E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.94 | mm | 0.0198 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.26 | mm | 0.0341 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 11.04 | mm | 0.0883 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.32 | mm | 0.0346 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.77 | mm | 0.0302 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.1 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
