# Miniature camera lens, 5 elements, 4.98 mm, f/2.48

- lens: US8576497B2/embodiment-7
- source: US8576497B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.98
- f_number: 2.48
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 8 aspheric surfaces. The focal length is 4.98 mm at f/2.48, with a
half field of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.3014 | 0.6 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.77779 | 1.953 | air | asphere |
| 3 | -17.3582 | 3 | 1.544 / 55.9 | element 2, asphere |
| 4 | -4.8202 | -0.325 | air | asphere |
| 5 | infinity | 0.385 | air | stop |
| 6 | 5.6452 | 2.994 | 1.62 / 60.3 | element 3 |
| 7 | -5.6452 | 0.05 | air |  |
| 8 | 7.5758 | 0.382 | 1.634 / 23.8 | element 4, asphere |
| 9 | 2.42889 | 0.171 | air | asphere |
| 10 | 23.1699 | 0.568 | 1.544 / 55.9 | element 5, asphere |
| 11 | -9.5214 | 3 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 2.657 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.343187 | 5.32151E-03 | -1.41075E-03 | 3.79184E-05 | 1.14685E-06 | 0 | 0 |
| 2 | -0.834183 | 2.42342E-02 | 4.98972E-04 | 1.17381E-04 | -5.83761E-05 | 0 | 0 |
| 3 | 0 | 2.47348E-03 | -3.01495E-04 | 1.55425E-04 | -1.76914E-05 | 0 | 0 |
| 4 | 0.335932 | -1.49478E-04 | 6.70273E-05 | -5.92443E-05 | 1.02585E-05 | 0 | 0 |
| 8 | -97.747 | -3.5872E-02 | 8.60092E-03 | -9.4095E-04 | 6.95737E-05 | -5.15384E-06 | -4.17365E-07 |
| 9 | -7.72907 | -9.55858E-03 | 1.51397E-03 | 9.03342E-04 | -1.54501E-04 | 0 | 0 |
| 10 | -1 | 2.32855E-02 | 2.50135E-03 | -4.1363E-04 | -3.63263E-05 | 0 | 0 |
| 11 | -99 | 1.15687E-02 | 1.04276E-02 | -2.02032E-03 | 8.03968E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.98 | mm | 0.0199 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.08 | mm | 0.0486 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 11.31 | mm | 0.0905 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.06 | mm | 0.0405 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.81 | mm | 0.0465 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 12.48 | mm | 0.0998 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
