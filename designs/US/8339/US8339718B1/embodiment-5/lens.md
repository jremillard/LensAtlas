# Miniature camera lens, 5 elements, 4.15 mm, f/2.7

- lens: US8339718B1/embodiment-5
- source: US8339718B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.15
- f_number: 2.7
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.15 mm at f/2.7, with a
half field of 34.6 degrees.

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
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.108 | air | stop |
| 2 | 1.93862 | 0.688 | 1.544 / 55.9 | element 1, asphere |
| 3 | -7.1712 | 0.114 | air | asphere |
| 4 | -4.3144 | 0.286 | 1.64 / 23.3 | element 2, asphere |
| 5 | -19.5695 | 0.594 | air | asphere |
| 6 | -3.3322 | 0.309 | 1.64 / 23.3 | element 3, asphere |
| 7 | -17.301 | 0.203 | air | asphere |
| 8 | 5.2283 | 1.033 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.0181 | 0.275 | air | asphere |
| 10 | -0.93094 | 0.345 | 1.544 / 55.9 | element 5, asphere |
| 11 | 7.7966 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.331 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.25062 | 5.17002E-03 | -3.0545E-02 | 2.86215E-02 | -4.14979E-02 | -3.36566E-02 | 5.15176E-03 | 0 |
| 3 | -1 | -8.15068E-02 | 4.25363E-02 | -1.73139E-01 | 3.98324E-03 | 1.18791E-01 | -5.35846E-02 | 0 |
| 4 | 3 | -5.09176E-02 | 9.90341E-02 | -3.01628E-01 | 2.01033E-01 | -1.07113E-01 | 8.38942E-02 | 0 |
| 5 | 3 | -3.14626E-02 | 2.17779E-02 | -1.01686E-01 | 3.30763E-03 | 1.28456E-02 | 4.55814E-03 | 0 |
| 6 | -10 | -2.6476E-01 | 1.09387E-01 | -1.10983E-01 | 7.63643E-02 | -2.78022E-02 | -3.0565E-03 | 0 |
| 7 | 3 | -2.88655E-01 | 2.06577E-01 | -1.14121E-01 | 6.38981E-02 | -4.15652E-03 | -3.18479E-03 | 0 |
| 8 | -10 | -1.99351E-01 | 9.04463E-02 | 6.42415E-03 | -1.98659E-02 | 6.36393E-03 | -8.91854E-04 | 0 |
| 9 | -0.777239 | 1.31863E-01 | -4.07443E-02 | 3.41444E-02 | -1.12072E-02 | 1.1863E-03 | -1.11082E-05 | 0 |
| 10 | -1.74422 | 1.0714E-01 | -4.07625E-02 | 7.94019E-03 | -6.92061E-04 | 3.43317E-05 | -1.25917E-06 | 2.2073E-07 |
| 11 | -1 | -1.09835E-02 | -5.76303E-03 | 1.11725E-03 | -3.86725E-05 | -1.55123E-05 | -3.97671E-07 | 3.50127E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.15 | mm | 0.0166 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.88 | mm | 0.023 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.71 | mm | 0.0697 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.51 | mm | 0.0521 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.66 | mm | 0.0133 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.51 | mm | 0.0121 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
