# Miniature camera lens, 5 elements, 3.71 mm, f/2.27

- lens: US8325429B2/embodiment-3
- source: US8325429B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.71
- f_number: 2.27
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.71 mm at f/2.27, with a
half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.72233 | 0.522 | 1.544 / 55.9 | element 1, asphere |
| 2 | 17.439 | 0.035 | air | asphere |
| 3 | infinity | 0.005 | air | stop |
| 4 | 3.5724 | 0.28 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.06413 | 0.466 | air | asphere |
| 6 | -22.1589 | 0.28 | 1.634 / 23.8 | element 3, asphere |
| 7 | 39.5502 | 0.107 | air | asphere |
| 8 | -2.67316 | 1.004 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.79236 | 0.043 | air | asphere |
| 10 | 3.9648 | 0.474 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.83298 | 0.8 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.673 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.34714 | 2.14267E-01 | -2.38722E-01 | 2.36266E-01 | -2.30972E-01 | 1.36699E-01 | -6.3742E-02 | 0 |
| 2 | -73.9758 | -5.78453E-02 | 9.51983E-02 | -2.62008E-01 | 2.35166E-01 | -1.30171E-01 | 2.59403E-02 | 0 |
| 4 | -4.0035 | -3.22421E-02 | 8.55417E-02 | 1.59755E-01 | -9.29726E-01 | 1.47907E+00 | -7.91055E-01 | 0 |
| 5 | -10.6945 | 1.46641E-01 | -1.4386E-01 | 3.60806E-01 | -4.28931E-01 | 2.05872E-01 | 3.75938E-02 | 0 |
| 6 | 83.4774 | -1.45404E-01 | -3.37313E-01 | 4.70946E-01 | -5.84901E-01 | 3.49272E-01 | 0 | 0 |
| 7 | 8.79978 | -1.82212E-02 | -1.20186E-01 | 4.32936E-02 | 2.73759E-02 | -1.26625E-02 | 0 | 0 |
| 8 | 2.75311 | 1.30496E-01 | 6.45182E-02 | -2.34599E-01 | 2.76377E-01 | -1.43321E-01 | 3.07757E-02 | -1.05124E-03 |
| 9 | -3.82107 | -2.05038E-01 | 1.56779E-01 | -1.23131E-01 | 5.57971E-02 | -2.74131E-03 | -1.30597E-03 | -3.78004E-04 |
| 10 | 1.93095 | -1.55578E-01 | 3.74929E-02 | 3.76657E-04 | -2.25675E-03 | 5.76331E-04 | -5.25924E-05 | 0 |
| 11 | -5.90033 | -8.53522E-02 | 3.26377E-02 | -1.03212E-02 | 2.26481E-03 | -2.96395E-04 | 1.77256E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.71 | mm | 0.0148 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.47 | mm | 0.0278 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.31 | mm | 0.0665 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -22.36 | mm | 0.179 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.74 | mm | 0.0139 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
