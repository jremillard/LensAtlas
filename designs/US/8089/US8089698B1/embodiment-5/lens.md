# Wide-angle lens, 4 elements, 0.71 mm, f/2

- lens: US8089698B1/embodiment-5
- source: US8089698B1
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.71
- f_number: 2
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Wide-angle optical lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 0.71 mm at f/2, with a half field of
75 degrees.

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
- Half field: 75.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.1128 | 0.93 | 1.53 / 55.8 | element 1, asphere |
| 2 | 0.69107 | 1.582 | air | asphere |
| 3 | 2.31538 | 1.992 | 1.65 / 21.4 | element 2, asphere |
| 4 | 13.0222 | 0.35 | air | asphere |
| 5 | infinity | 0.092 | air | stop |
| 6 | 3.7539 | 0.934 | 1.514 / 56.8 | element 3, asphere |
| 7 | -5.1895 | 0.157 | air | asphere |
| 8 | 2.50629 | 1.165 | 1.514 / 56.8 | element 4, asphere |
| 9 | -1.15382 | 0.401 | air | asphere |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.403 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -17.8387 | -1.29046E-03 | 2.71881E-05 | 3.46633E-07 | -1.30291E-08 |
| 2 | -0.913344 | -5.25002E-02 | -3.87011E-03 | 1.34614E-03 | -5.68714E-04 |
| 3 | -0.971656 | 4.16563E-03 | 4.22049E-03 | -7.24911E-05 | 3.51896E-05 |
| 4 | -1 | 7.3323E-02 | -6.4645E-03 | -1.60199E-03 | 1.55698E-02 |
| 6 | 1.7456 | -2.93881E-03 | 1.35619E-02 | -1.13457E-02 | 3.62561E-03 |
| 7 | -1 | -1.44845E-01 | -3.47571E-02 | 6.01209E-02 | -1.15071E-02 |
| 8 | -1 | -1.71334E-01 | 9.30001E-02 | -1.04509E-01 | 2.27174E-02 |
| 9 | -0.558748 | 2.08024E-01 | -2.4951E-02 | -2.93697E-02 | 9.77848E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.71 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.52 | mm | 0.0122 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.04 | mm | 0.0323 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.4 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.72 | mm | 0.0138 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
