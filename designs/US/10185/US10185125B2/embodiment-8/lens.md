# Miniature camera lens, 5 elements, 3.28 mm, f/1.87

- lens: US10185125B2/embodiment-8
- source: US10185125B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.28
- f_number: 1.87
- half_field_deg: 43.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
system, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 3.28 mm at f/1.87, with a half field of 43.8 degrees.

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
- Half field: 43.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.455 | 0.477 | 1.545 / 56.1 | element 1, asphere |
| 2 | 3.523 | 0.101 | air | asphere |
| 3 | infinity | 0.241 | air | stop |
| 4 | -9.626 | 0.358 | 1.544 / 56 | element 2, asphere |
| 5 | -2.534 | 0.03 | air | asphere |
| 6 | -10.485 | 0.307 | 1.66 / 20.4 | element 3, asphere |
| 7 | 8.46 | 0.451 | air | asphere |
| 8 | -1.945 | 0.699 | 1.588 / 32.1 | element 4, asphere |
| 9 | -0.72 | 0.03 | air | asphere |
| 10 | -63.658 | 0.617 | 1.592 / 27.6 | element 5, asphere |
| 11 | 0.905 | 0.7 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.246 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.63453 | -3.7141E-02 | 1.0936E-01 | -3.7079E-01 | 5.2497E-01 | -3.5556E-01 | 3.7373E-02 | 0 |
| 2 | 1.5372 | 1.0444E-02 | -8.605E-02 | 2.4696E-01 | -4.9602E-01 | 2.5954E-01 | 0 | 0 |
| 4 | -14.475 | -4.6122E-02 | -1.39E-03 | -6.1584E-01 | 1.7732E+00 | -2.6258E+00 | 1.3894E+00 | 0 |
| 5 | 0.50225 | -3.4572E-01 | 1.0415E+00 | -2.6174E+00 | 3.4362E+00 | -2.4035E+00 | 6.4617E-01 | 0 |
| 6 | 16.732 | -5.2632E-01 | 1.4438E+00 | -4.7617E+00 | 1.0571E+01 | -1.5572E+01 | 1.3196E+01 | -4.8464E+00 |
| 7 | 18.134 | -2.25E-01 | 3.3321E-01 | -7.4368E-01 | 1.0832E+00 | -9.7627E-01 | 4.6483E-01 | -7.8277E-02 |
| 8 | -3.4174 | -1.8064E-01 | 4.0085E-01 | -1.2295E+00 | 1.9705E+00 | -1.7591E+00 | 8.3317E-01 | -1.5797E-01 |
| 9 | -3.0199 | -1.1214E-01 | -1.3177E-01 | 4.0363E-01 | -6.0483E-01 | 4.7894E-01 | -1.7807E-01 | 2.4802E-02 |
| 10 | -1 | -5.6756E-03 | -9.2697E-02 | 8.0398E-02 | -3.1236E-02 | 5.8126E-03 | -4.1642E-04 | 0 |
| 11 | -7.5122 | -6.3079E-02 | 2.0961E-02 | -6.3072E-03 | 1.2509E-03 | -1.501E-04 | 7.7536E-06 | -2.9661E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.28 | mm | 0.0131 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.21 | mm | 0.0337 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.21 | mm | 0.0497 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.05 | mm | 0.0564 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.6 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.5 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
