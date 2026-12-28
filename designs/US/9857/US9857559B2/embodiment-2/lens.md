# Miniature camera lens, 6 elements, 6.07 mm, f/2.4

- lens: US9857559B2/embodiment-2
- source: US9857559B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.07
- f_number: 2.4
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 6.07 mm at f/2.4, with a half field of 22 degrees.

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
- Half field: 22.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.469 | air | stop |
| 2 | 1.856 | 0.694 | 1.544 / 55.9 | element 1, asphere |
| 3 | 11.18 | 0.077 | air | asphere |
| 4 | 18.112 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.398 | 0.368 | air | asphere |
| 6 | 4.073 | 0.592 | 1.544 / 55.9 | element 3, asphere |
| 7 | 11.198 | 0.901 | air | asphere |
| 8 | -2.54 | 0.338 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.503 | 0.03 | air | asphere |
| 10 | 2.595 | 0.435 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.136 | 0.706 | air | asphere |
| 12 | -3.863 | 0.431 | 1.544 / 55.9 | element 6, asphere |
| 13 | -21.734 | 0.475 | air | asphere |
| 14 | infinity | 0.285 | 1.517 / 64.2 |  |
| 15 | infinity | 0.609 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.17378 | -2.2843E-03 | -5.4466E-03 | 1.6515E-02 | -2.5082E-02 | 1.6995E-02 | -5.0445E-03 |
| 3 | -1 | -5.1227E-02 | 6.7566E-02 | -1.8551E-02 | -4.5702E-02 | 4.1245E-02 | -1.073E-02 |
| 4 | 50 | -1.175E-01 | 1.8145E-01 | -1.1029E-01 | -3.2424E-04 | 3.4657E-02 | -1.0908E-02 |
| 5 | -17.548 | -4.9402E-02 | 1.119E-01 | -6.9735E-02 | 2.0478E-02 | 7.3267E-03 | -1.4475E-04 |
| 6 | -1.0073 | -8.0771E-02 | -2.1948E-03 | -3.9664E-03 | 1.5094E-02 | -1.2059E-02 | 5.786E-03 |
| 7 | -3.5173 | -4.3747E-02 | -2.8477E-02 | 1.0613E-02 | 1.4782E-03 | -2.8401E-03 | 1.1588E-03 |
| 8 | -1.2659 | 1.5739E-01 | -2.2709E-01 | 1.6973E-01 | -1.0303E-01 | 2.962E-02 | -2.0459E-03 |
| 9 | 0.18214 | 8.3586E-02 | -8.8761E-02 | 4.8741E-02 | -2.4788E-02 | 6.0066E-03 | -5.2468E-05 |
| 10 | -12.613 | -1.4953E-01 | 4.0819E-02 | -1.6126E-02 | 5.1557E-03 | -8E-04 | -4.9155E-04 |
| 11 | -9.4963 | -5.319E-02 | 6.1885E-03 | 1.1721E-02 | -5.6278E-03 | 9.269E-04 | -3.6645E-05 |
| 12 | -8.5912 | -3.4194E-02 | 1.0457E-02 | -7.3614E-04 | 8.7954E-05 | 1.561E-05 | -2.3279E-06 |
| 13 | -12.603 | -3.7245E-02 | 5.8712E-03 | -1.3906E-03 | 5.6291E-05 | -1.9796E-06 | -1.096E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.07 | mm | 0.0243 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.99 | mm | 0.0319 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.58 | mm | 0.0526 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.43 | mm | 0.0914 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 58.81 | mm | 0.47 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -33.25 | mm | 0.266 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.71 | mm | 0.0697 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
