# Miniature camera lens, 4 elements, 4.24 mm, f/2.85

- lens: US7869142B2/embodiment-3
- source: US7869142B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: 2.85
- half_field_deg: 33.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for
taking image". It has 4 elements and 8 aspheric surfaces. The focal length is 4.24 mm at f/2.85,
with a half field of 33.7 degrees.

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
- Half field: 33.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop |
| 2 | 1.51834 | 0.599 | 1.544 / 55.9 | element 1, asphere |
| 3 | -23.7377 | 0.05 | air | asphere |
| 4 | 9.6736 | 0.32 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.36057 | 0.745 | air | asphere |
| 6 | -0.84316 | 0.364 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.98064 | 0.05 | air | asphere |
| 8 | 2.01556 | 0.691 | 1.53 / 55.8 | element 4, asphere |
| 9 | 1.96939 | 0.8 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.3 | air |  |
| 12 | infinity | 0.4 | 1.517 / 64.2 |  |
| 13 | infinity | 0.335 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.947626 | 7.29182E-03 | -8.03325E-03 | -4.11333E-02 | -2.20049E-01 | 3.60374E-01 | -5.25833E-02 | -3.80868E-01 |
| 3 | -436.046 | -1.27714E-01 | -7.93891E-03 | -6.88375E-02 | -3.98449E-02 | 8.91153E-02 | 5.88562E-02 | -2.29593E-01 |
| 4 | -363.39 | 3.89137E-03 | -1.58039E-02 | 1.51037E-02 | -1.08148E-01 | 3.11765E-01 | -6.51139E-02 | -1.94268E-01 |
| 5 | -4.55198 | 1.26188E-01 | 3.4847E-02 | 6.36796E-02 | -1.6032E-01 | 8.97582E-02 | 3.43467E-01 | -3.25355E-01 |
| 6 | -4.30965 | -3.64845E-01 | 3.1463E-01 | 1.15843E-02 | -8.04019E-02 | -3.25299E-01 | 7.30142E-01 | -5.88094E-01 |
| 7 | -1.5034 | -3.60781E-02 | -3.07211E-03 | 8.18925E-02 | 5.6456E-02 | -4.96281E-02 | -4.72385E-02 | 2.73407E-02 |
| 8 | -18.8859 | -7.21243E-02 | 3.79901E-02 | -1.06076E-02 | 1.2221E-03 | 1.20602E-04 | -7.0095E-05 | 8.21767E-06 |
| 9 | -13.358 | -6.78385E-02 | 1.96378E-02 | -5.07918E-03 | 6.82124E-04 | -2.86066E-06 | -1.2881E-05 | 7.72468E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.017 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.64 | mm | 0.0211 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.03 | mm | 0.0402 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -165.01 | mm | 1.32 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 38.77 | mm | 0.31 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
