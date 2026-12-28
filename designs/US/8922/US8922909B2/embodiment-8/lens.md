# Miniature camera lens, 5 elements, 3.87 mm, f/2.2

- lens: US8922909B2/embodiment-8
- source: US8922909B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.87
- f_number: 2.2
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.87 mm at f/2.2, with a
half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.259 | air | stop |
| 2 | 1.617 | 0.559 | 1.535 / 55.7 | element 1, asphere |
| 3 | 226.988 | 0.107 | air | asphere |
| 4 | 3.681 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.735 | 0.328 | air | asphere |
| 6 | -16.403 | 0.48 | 1.53 / 55.8 | element 3, asphere |
| 7 | -2.449 | 0.34 | air | asphere |
| 8 | -0.636 | 0.23 | 1.543 / 56.5 | element 4, asphere |
| 9 | -1.168 | 0.099 | air | asphere |
| 10 | 1.389 | 1.432 | 1.53 / 55.8 | element 5, asphere |
| 11 | 2.366 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.393 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.88082 | -1.5535E-02 | -1.1634E-02 | 2.266E-02 | -9.9282E-02 | 2.0936E-01 | -2.2924E-01 | 7.1675E-02 |
| 3 | -7.5 | 1.1586E-02 | 2.9889E-03 | 9.0217E-02 | -2.8496E-01 | 2.7221E-01 | -2.2455E-01 | 7.2529E-02 |
| 4 | -49.085 | -1.7296E-02 | 3.3097E-02 | -6.5563E-02 | -4.4848E-02 | -5.5306E-02 | 2.0189E-02 | 3.5168E-03 |
| 5 | -9.0858 | 6.8448E-02 | 1.4822E-02 | -3.6757E-01 | 1.4964E+00 | -2.9482E+00 | 2.692E+00 | -9.1651E-01 |
| 6 | 5 | -7.2397E-02 | -1.1351E-02 | -3.3709E-04 | -6.6748E-03 | -3.5522E-02 | 3.0035E-01 | -1.9621E-01 |
| 7 | 3.3809 | 2.3011E-02 | -1.5023E-01 | 4.4313E-01 | -6.9205E-01 | 6.3297E-01 | -2.2842E-01 | 2.7817E-02 |
| 8 | -3.9779 | -1.9799E-01 | 2.4576E-01 | -4.7164E-02 | -3.2774E-02 | 8.5599E-03 | 2.4764E-02 | -1.6562E-02 |
| 9 | -0.70568 | 7.9182E-02 | 1.911E-02 | 3.296E-02 | -4.5132E-03 | -5.4231E-03 | -1.5136E-03 | 7.8275E-04 |
| 10 | -18.711 | -1.1917E-01 | 5.9979E-02 | -3.0297E-02 | 1.0395E-02 | -1.6425E-03 | 7.5671E-05 | 2.505E-06 |
| 11 | -7.675 | -4.7231E-02 | 1.3998E-02 | -4.3665E-03 | 5.6352E-04 | 9.8797E-06 | -1.104E-05 | 8.8446E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.87 | mm | 0.0155 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.04 | mm | 0.0243 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.3 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.37 | mm | 0.043 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.03 | mm | 0.0242 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.21 | mm | 0.0337 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
