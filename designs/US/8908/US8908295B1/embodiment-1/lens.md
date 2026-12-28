# Miniature camera lens, 6 elements, 4.4 mm, f/2

- lens: US8908295B1/embodiment-1
- source: US8908295B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4
- f_number: 2
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.4 mm at f/2, with a
half field of 37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.268 | air | stop |
| 2 | 2.078 | 0.609 | 1.544 / 55.9 | element 1, asphere |
| 3 | 14.095 | 0.2 | air | asphere |
| 4 | -3.361 | 0.275 | 1.64 / 23.3 | element 2, asphere |
| 5 | -14.778 | 0.123 | air | asphere |
| 6 | 2.301 | 0.275 | 1.64 / 23.3 | element 3, asphere |
| 7 | 1.983 | 0.095 | air | asphere |
| 8 | 2.752 | 0.616 | 1.544 / 55.9 | element 4, asphere |
| 9 | 13.004 | 0.559 | air | asphere |
| 10 | -3.05 | 0.602 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.24 | 0.233 | air | asphere |
| 12 | -9.59 | 0.934 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.653 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -8.2715 | 9.7678E-02 | -6.0842E-02 | 2.8108E-02 | -1.6688E-02 | 9.1599E-03 | -4.6911E-03 |
| 3 | -1 | -3.1774E-02 | 1.6161E-03 | 1.0252E-02 | 1.6666E-05 | -3.0392E-02 | 1.4177E-02 |
| 4 | -28.882 | 3.8251E-02 | -7.6693E-03 | 4.1824E-02 | -5.1134E-02 | 2.581E-03 | 7.7054E-03 |
| 5 | -29.666 | 8.3908E-02 | -2.6504E-02 | -1.5127E-02 | 3.1282E-02 | -3.5067E-02 | 1.0282E-02 |
| 6 | 1.6438 | -1.6567E-01 | 1.5119E-02 | -3.7998E-02 | 2.6061E-02 | -1.0275E-02 | 7.4298E-04 |
| 7 | -0.38035 | -1.2205E-01 | -1.4299E-02 | 1.3309E-02 | -4.6602E-04 | 1.4345E-03 | 0 |
| 8 | -2.0433 | -2.0511E-02 | -3.0954E-03 | 3.5012E-04 | 1.258E-03 | 1.0521E-03 | -8.1166E-04 |
| 9 | -30 | 1.1378E-03 | -1.7037E-03 | 4.4906E-04 | -4.4334E-04 | -3.2969E-04 | -5.4817E-05 |
| 10 | 2.2402 | 2.7042E-02 | 1.1152E-03 | -3.3345E-02 | 3.0891E-02 | -1.0617E-02 | 1.4326E-03 |
| 11 | -3.6841 | -6.6458E-02 | 3.9729E-02 | -2.7787E-02 | 9.7745E-03 | 1.8187E-04 | -3.3818E-04 |
| 12 | -1 | -3.9636E-02 | -8.0149E-03 | 7.0411E-03 | -1.7457E-03 | 1.1873E-04 | 3.0573E-06 |
| 13 | -7.528 | -3.5793E-02 | 9.2783E-03 | -1.9334E-03 | 2.3472E-04 | -1.6486E-05 | 4.9346E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.86 | mm | 0.0549 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -33.94 | mm | 0.272 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.28 | mm | 0.0502 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.44 | mm | 0.0275 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.56 | mm | 0.0205 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
