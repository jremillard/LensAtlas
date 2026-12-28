# Miniature camera lens, 5 elements, 3.29 mm, f/2.8

- lens: US8369027B2/embodiment-3
- source: US8369027B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.29
- f_number: 2.8
- half_field_deg: 34.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.29 mm at f/2.8, with a
half field of 34.2 degrees.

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
- Half field: 34.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.75126 | 0.407 | 1.544 / 55.9 | element 1, asphere |
| 2 | -6.6603 | -0.033 | air | asphere |
| 3 | infinity | 0.133 | air | stop |
| 4 | -5.5198 | 0.28 | 1.634 / 23.8 | element 2, asphere |
| 5 | -31.25 | 0.503 | air | asphere |
| 6 | -2.1027 | 0.252 | 1.607 / 26.6 | element 3, asphere |
| 7 | 13.1068 | 0.13 | air | asphere |
| 8 | -6.9367 | 0.718 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.5623 | 0.08 | air | asphere |
| 10 | 8.3333 | 0.291 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.66197 | 0.55 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.825 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -11.9058 | 1.76296E-01 | -4.97147E-01 | 3.36502E-01 | -4.50765E-01 | -8.94101E-01 | 1.04242E+00 | -2.15777E-02 |
| 2 | -49 | -4.006E-01 | 7.10267E-01 | -1.65334E+00 | 1.98721E+00 | -1.97396E+00 | 1.49388E+00 | 1.02215E-06 |
| 4 | -36.339 | -3.38598E-01 | 1.60107E+00 | -3.33248E+00 | 3.81276E+00 | 1.41467E+00 | -4.51671E+00 | 9.95514E-07 |
| 5 | -38.5069 | -9.07143E-02 | 4.06456E-01 | 4.99846E-01 | -2.50655E+00 | 3.44439E+00 | -1.14527E+00 | 9.95953E-07 |
| 6 | 3.70336 | -4.77148E-01 | -2.02311E-01 | 1.04828E+00 | 1.20936E+00 | -1.91051E+00 | -6.67573E-03 | 0 |
| 7 | -29.2927 | -6.43523E-01 | 6.9436E-01 | -6.88203E-01 | 8.83642E-01 | -4.49658E-01 | 1.95708E-02 | 0 |
| 8 | -9.78407 | -5.09732E-01 | 9.92757E-01 | -1.18008E+00 | 1.11558E+00 | -7.03563E-01 | 2.29774E-01 | -2.97738E-02 |
| 9 | -3.36436 | -3.89047E-01 | 5.04368E-01 | -4.2821E-01 | 4.09006E-01 | -2.23287E-01 | 3.42697E-02 | 5.01789E-03 |
| 10 | 0 | -4.94928E-02 | -1.94479E-03 | 3.24772E-02 | -4.32102E-02 | 2.96461E-02 | -1.00899E-02 | 1.30658E-03 |
| 11 | -6.16085 | -1.45204E-01 | 1.09582E-01 | -6.77638E-02 | 2.60765E-02 | -5.44936E-03 | 4.50929E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.29 | mm | 0.0132 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.59 | mm | 0.0207 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.62 | mm | 0.085 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.97 | mm | 0.0238 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.08 | mm | 0.00864 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.34 | mm | 0.0107 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
