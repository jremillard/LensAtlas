# Miniature camera lens, 6 elements, 6.28 mm, f/2.15

- lens: US10782505B2/embodiment-6
- source: US10782505B2
- example: Embodiment 6, TABLE-US-00020 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.28
- f_number: 2.15
- half_field_deg: 19.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly,
imaging apparatus and electronic device". It has 6 elements and 13 aspheric surfaces. The focal
length is 6.28 mm at f/2.15, with a half field of 19.6 degrees.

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
- Half field: 19.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.046 | 0.241 | 1.545 / 56 | element 1, asphere |
| 2 | 1.872 | 0.683 | air | asphere |
| 3 | infinity | -0.663 | air | stop, asphere |
| 4 | 1.678 | 1.109 | 1.545 / 56 | element 2, asphere |
| 5 | -11.838 | 0.205 | air | asphere |
| 6 | 328.821 | 0.218 | 1.688 / 18.7 | element 3, asphere |
| 7 | 3.334 | 0.652 | air | asphere |
| 8 | 19.443 | 0.237 | 1.544 / 56 | element 4, asphere |
| 9 | 3.809 | 0.716 | air | asphere |
| 10 | -11.444 | 0.517 | 1.688 / 18.7 | element 5, asphere |
| 11 | -4.076 | 0.922 | air | asphere |
| 12 | -2.871 | 0.331 | 1.534 / 55.9 | element 6, asphere |
| 13 | -16.225 | 0.284 | air | asphere |
| 14 | infinity | 0.104 | 1.517 / 64.2 |  |
| 15 | infinity | 0.375 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.34199 | -1.1303E-03 | 8.4947E-03 | -5.3916E-03 | 2.8217E-03 | -8.2679E-04 | 0 | 0 |
| 2 | -0.18522 | -6.7632E-03 | 1.6796E-02 | -1.4034E-02 | 8.0651E-03 | -2.3334E-03 | 1.0529E-05 | 0 |
| 3 | -0.36452 | -8.5579E-04 | -8.2415E-03 | 8.395E-03 | -2.739E-03 | 2.8656E-04 | -3.9852E-05 | 0 |
| 4 | 0.0075498 | -5.8966E-03 | 4.6422E-03 | -9.9749E-03 | 6.5804E-03 | -2.7466E-03 | 3.8996E-04 | 0 |
| 5 | -89.361 | -1.7471E-02 | 2.4316E-02 | -1.3728E-02 | 3.541E-03 | -3.7269E-04 | 1.872E-04 | 0 |
| 6 | -65.735 | -1.004E-01 | 2.4177E-01 | -2.0584E-01 | 1.0457E-01 | -3.1461E-02 | 4.4118E-03 | 0 |
| 7 | -36.296 | 3.195E-02 | 1.2319E-01 | -1.8414E-02 | -2.8125E-02 | 2.5556E-02 | 4.9333E-05 | 0 |
| 8 | 2.2728 | -1.0135E-01 | 2.1107E-01 | -1.0963E-01 | 9.936E-03 | 1.7766E-02 | -6.7998E-03 | 4.2625E-06 |
| 9 | -30.197 | -9.0897E-03 | 1.2229E-01 | -3.8286E-02 | -3.4077E-02 | 3.5805E-02 | -1.0202E-02 | 0 |
| 10 | 37.43 | -5.4644E-02 | -3.7945E-02 | 4.6558E-02 | -4.9034E-02 | 2.2471E-02 | -5.5561E-03 | 0 |
| 11 | 4.4079 | -3.1504E-02 | -2.0298E-02 | 1.7252E-02 | -1.1117E-02 | 2.946E-03 | -4.2598E-04 | -7.8076E-06 |
| 12 | -8.0948 | -1.1999E-01 | 3.4002E-02 | 6.4776E-03 | -9.7858E-03 | 3.673E-03 | -5.9083E-04 | 0 |
| 13 | -26.636 | -1.064E-01 | 3.1984E-02 | -4.0751E-03 | -1.7403E-03 | 8.7516E-04 | -1.6596E-04 | -3.137E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.28 | mm | 0.0251 | printed | TABLE-US-00020 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -79.13 | mm | 0.633 | printed | TABLE-US-00020 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.78 | mm | 0.0222 | printed | TABLE-US-00020 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.9 | mm | 0.051 | printed | TABLE-US-00020 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.75 | mm | 0.07 | printed | TABLE-US-00020 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.95 | mm | 0.0716 | printed | TABLE-US-00020 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.59 | mm | 0.0527 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
