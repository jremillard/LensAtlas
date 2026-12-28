# Miniature camera lens, 5 elements, 4.4 mm, f/2.6

- lens: US8456757B2/table-16
- source: US8456757B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4
- f_number: 2.6
- half_field_deg: 33.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.4 mm at f/2.6, with a
half field of 33.2 degrees.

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
- Half field: 33.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.68337 | 0.645 | 1.544 / 55.9 | element 1, asphere |
| 2 | -11.9928 | 0.035 | air | asphere |
| 3 | infinity | 0.065 | air | stop |
| 4 | 13.6986 | 0.28 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.76598 | 0.184 | air | asphere |
| 6 | 2.57468 | 0.471 | 1.633 / 23.4 | element 3, asphere |
| 7 | 3.2809 | 0.582 | air | asphere |
| 8 | -7.4189 | 0.849 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.07803 | 0.377 | air | asphere |
| 10 | -1.11382 | 0.35 | 1.544 / 55.9 | element 5, asphere |
| 11 | -24.2542 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.384 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.795363 | 1.2113E-02 | 8.29191E-03 | -3.1694E-02 | 3.64252E-02 | -2.39299E-02 | 0 |
| 2 | -1 | 7.95628E-02 | -1.15102E-01 | 1.1438E-01 | -1.20757E-01 | 4.95671E-02 | 0 |
| 4 | -90 | 7.71133E-02 | -5.75647E-02 | 8.17528E-02 | -1.23138E-01 | 6.82891E-02 | 0 |
| 5 | -9.31008 | 1.49572E-01 | -7.80682E-02 | 1.15666E-01 | -6.28572E-02 | 1.02689E-02 | 0 |
| 6 | -22.6453 | 5.8473E-02 | -1.37701E-01 | 1.34107E-01 | -3.99191E-02 | 0 | 0 |
| 7 | -15.7082 | 1.75525E-02 | -1.63691E-02 | -1.87046E-02 | 2.78991E-02 | -5.12225E-04 | -4.12593E-03 |
| 8 | 1.59757 | -8.74946E-02 | 3.39475E-02 | 1.11678E-02 | -1.43375E-02 | 7.31358E-04 | 1.33508E-03 |
| 9 | -0.839115 | 8.17336E-02 | -3.34545E-02 | 3.65165E-02 | -9.55402E-03 | -1.93053E-04 | 1.42641E-04 |
| 10 | -2.12771 | 1.0624E-01 | -3.40381E-02 | 6.78338E-03 | -7.34436E-04 | 2.51859E-05 | 1.36232E-06 |
| 11 | -1 | 1.71818E-02 | -1.46079E-02 | 3.00054E-03 | -2.70471E-04 | -1.42339E-05 | 3.75991E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.76 | mm | 0.0221 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.23 | mm | 0.0258 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.02 | mm | 0.12 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.21 | mm | 0.0177 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.16 | mm | 0.0173 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
