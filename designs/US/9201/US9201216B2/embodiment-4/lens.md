# Miniature camera lens, 6 elements, 4.55 mm, f/1.9

- lens: US9201216B2/embodiment-4
- source: US9201216B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.55
- f_number: 1.9
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.55 mm at f/1.9, with a half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.185 | air | stop |
| 2 | 2.368 | 0.401 | 1.56 / 56 | element 1, asphere |
| 3 | 2.1 | 0.144 | air | asphere |
| 4 | 1.989 | 0.579 | 1.535 / 55.7 | element 2, asphere |
| 5 | -163.526 | 0.05 | air | asphere |
| 6 | 5.29 | 0.312 | 1.639 / 23.5 | element 3, asphere |
| 7 | 2.101 | 0.172 | air | asphere |
| 8 | 7.684 | 0.712 | 1.535 / 55.7 | element 4, asphere |
| 9 | -5.915 | 0.58 | air | asphere |
| 10 | -15.858 | 0.738 | 1.639 / 23.5 | element 5, asphere |
| 11 | -49.231 | 0.139 | air | asphere |
| 12 | 2.148 | 0.85 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.476 | 0.7 | air | asphere |
| 14 | infinity | 0.15 | 1.517 / 64.2 |  |
| 15 | infinity | 0.404 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.9886 | -2.3095E-02 | -1.9804E-03 | -2.6898E-03 | -5.2324E-04 | -1.4406E-03 | 5.7495E-04 | 0 |
| 3 | -4.8206 | -7.7276E-02 | -2.8578E-02 | 1.0075E-02 | 8.4634E-03 | -7.2517E-03 | 1.6673E-03 | 0 |
| 4 | -4.297 | 8.7409E-04 | -2.261E-02 | -5.2309E-03 | 6.8344E-03 | 1.051E-03 | -1.0142E-03 | 0 |
| 5 | -2.671 | 6.7928E-02 | 1.2522E-02 | -2.5227E-02 | -7.8041E-03 | 8.7892E-03 | -1.9027E-03 | 0 |
| 6 | -19.984 | -3.2817E-02 | 3.7923E-02 | -2.8382E-02 | -6.3503E-03 | 1.0622E-02 | -2.415E-03 | 0 |
| 7 | -4.666 | -2.7111E-02 | 4.0992E-02 | -4.5463E-02 | 2.2046E-02 | -4.8462E-03 | 3.6709E-04 | 0 |
| 8 | -0.80101 | 1.8137E-02 | 4.1092E-03 | 5.5748E-03 | -5.1634E-03 | 1.2072E-03 | 4.9311E-04 | -1.837E-04 |
| 9 | 2.8574 | -4.1161E-03 | -2.2113E-02 | 2.6087E-02 | -1.4231E-02 | 6.1527E-03 | -7.9443E-04 | 0 |
| 10 | -9.7133 | 4.2202E-02 | -7.3603E-02 | 6.4176E-02 | -5.8871E-02 | 3.3981E-02 | -1.0582E-02 | 1.3382E-03 |
| 11 | 1.5488 | -4.7263E-02 | 7.1289E-02 | -6.4313E-02 | 2.9507E-02 | -7.6788E-03 | 1.0697E-03 | -6.0943E-05 |
| 12 | -15.306 | -9.0507E-02 | 1.7675E-02 | -2.8586E-03 | 2.6984E-05 | 4.3984E-05 | 4.9484E-06 | -9.2829E-07 |
| 13 | -4.8589 | -4.6497E-02 | 1.002E-02 | -1.5213E-03 | 1.2498E-04 | -4.6066E-06 | 2.0601E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.55 | mm | 0.0182 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -71.22 | mm | 0.57 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.68 | mm | 0.0294 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.67 | mm | 0.0454 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.36 | mm | 0.0509 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -36.93 | mm | 0.295 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -15.79 | mm | 0.126 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
