# Miniature camera lens, 5 elements, 3.87 mm, f/2.6

- lens: US8717688B2/embodiment-8
- source: US8717688B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.87
- f_number: 2.6
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.87 mm at f/2.6, with a half field
of 36.1 degrees.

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
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.172 | air | stop |
| 2 | 1.417 | 0.461 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.959 | 0.179 | air | asphere |
| 4 | -11.654 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 6.682 | 0.225 | air | asphere |
| 6 | 4.104 | 0.308 | 1.544 / 55.9 | element 3, asphere |
| 7 | -36.937 | 0.398 | air | asphere |
| 8 | -0.913 | 0.28 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.111 | 0.191 | air | asphere |
| 10 | 3.192 | 1.144 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.913 | 0.6 | air | asphere |
| 12 | infinity | 0.11 | 1.514 / 56.5 |  |
| 13 | infinity | 0.405 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.31319 | -1.0872E-02 | -1.7654E-02 | -1.0489E-01 | 4.133E-02 | -1.7054E-01 | 4.4995E-03 | 0 |
| 3 | -10.613 | -1.138E-01 | -8.258E-02 | 2.7205E-02 | -9.3063E-02 | 4.1835E-02 | -2.6189E-03 | 0 |
| 4 | -70.253 | -1.5648E-01 | 3.9632E-01 | -3.02E-01 | 2.7603E-01 | -2.4362E-03 | -6.3286E-02 | 0 |
| 5 | 16.474 | -1.8076E-01 | 5.2734E-01 | -3.0963E-01 | 2.2902E-01 | -3.3467E-03 | 2.9986E-03 | 0 |
| 6 | -70.193 | -1.5993E-01 | -1.8602E-01 | 2.3915E-01 | 2.7271E-02 | -2.283E-01 | 3.0665E-01 | -1.5454E-01 |
| 7 | -88.294 | -8.1641E-02 | -1.9529E-01 | 1.8735E-01 | 4.1808E-03 | -2.1235E-02 | -6.1617E-03 | 0 |
| 8 | -2.7177 | 1.2769E-01 | -4.0598E-01 | 4.3522E-01 | -1.5476E-01 | -2.2101E-02 | 1.7729E-04 | -3.8484E-03 |
| 9 | -0.59606 | 1.7389E-01 | -1.1521E-01 | 4.9008E-02 | 5.4943E-02 | -2.5561E-02 | -2.7211E-02 | 1.4857E-02 |
| 10 | -44.582 | -1.4602E-01 | 4.5465E-02 | -1.5645E-02 | 2.7496E-03 | 8.6615E-04 | -5.5623E-05 | -5.2443E-05 |
| 11 | -10.179 | -5.821E-02 | 1.9339E-02 | -6.5404E-03 | 1.3437E-03 | -1.5334E-04 | 7.1688E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.87 | mm | 0.0155 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.09 | mm | 0.0247 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.5 | mm | 0.052 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.81 | mm | 0.0545 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -17.75 | mm | 0.142 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.81 | mm | 0.102 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
