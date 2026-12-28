# Miniature camera lens, 5 elements, 4.71 mm, f/2.2

- lens: US9798116B2/example-6
- source: US9798116B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.71
- f_number: 2.2
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU., LTD. from the patent "Imaging lens composed of six optical
elements". It has 5 elements and 12 aspheric surfaces. The focal length is 4.71 mm at f/2.2, with a
half field of 35.7 degrees.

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
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.39 | air | stop |
| 2 | 1.614 | 0.628 | 1.544 / 55.57 | element 1, asphere |
| 3 | 12.591 | 0.088 | air | asphere |
| 4 | 4.535 | 0.22 | 1.635 / 23.97 | element 2, asphere |
| 5 | 2.161 | 0.599 | air | asphere |
| 6 | -6.796 | 0.307 | 1.544 / 55.57 | element 3, asphere |
| 7 | -2.857 | 0.369 | air | asphere |
| 8 | -1.113 | 0.277 | 1.639 / 23.23 | element 4, asphere |
| 9 | -1.335 | 0.389 | air | asphere |
| 10 | 3.017 | 0.948 | 1.544 / 55.57 | element 5, asphere |
| 11 | 1.951 | 0.204 | air | asphere |
| 12 | infinity | 0.322 | 1.535 / 55.66 | asphere |
| 13 | infinity | 0.115 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.729 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 9.239E-04 | 1.929E-02 | -2.631E-02 | -2.527E-03 | 3.072E-02 | -1.692E-02 | 0 |
| 3 | 24.74 | -5.801E-02 | 5.65E-02 | -1.45E-02 | -8.675E-03 | 1.08E-02 | -8.963E-03 | 0 |
| 4 | -50.29 | -7.901E-02 | 9.725E-02 | 1.355E-02 | -5.394E-02 | 1.46E-02 | 0 | 0 |
| 5 | -8.615 | 2.753E-02 | 5.177E-02 | 7.271E-02 | -1.021E-01 | 5.637E-02 | -2.927E-03 | 0 |
| 6 | 0 | -9.798E-02 | -2.279E-02 | 1.802E-02 | 2.425E-02 | -6.249E-03 | 1.228E-02 | -8.61E-03 |
| 7 | 2.349 | -2.487E-02 | -4.689E-02 | 5.196E-02 | 0 | 0 | 0 | 0 |
| 8 | -4.092 | -2.818E-02 | -2.885E-03 | 4.449E-02 | -1.898E-02 | -1.577E-03 | 1.383E-03 | 0 |
| 9 | -0.7796 | 8.952E-02 | -2.53E-02 | 1.211E-02 | 3.216E-03 | -1.315E-03 | -6.889E-04 | 1.876E-04 |
| 10 | -26.27 | -1.046E-01 | 3.896E-02 | -1.86E-02 | 7.501E-03 | -1.659E-03 | 1.834E-04 | -8.133E-06 |
| 11 | -9.941 | -5.639E-02 | 1.065E-02 | -3.088E-03 | 7.829E-04 | -1.128E-04 | 8.11E-06 | -2.241E-07 |
| 12 | 0 | -7.612E-03 | -1.015E-04 | 4.157E-05 | 1.265E-07 | 0 | 0 | 0 |
| 13 | 0 | 6.29E-03 | -1.65E-03 | -2.549E-06 | 5.363E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.71 | mm | 0.0188 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.51 | mm | 0.00604 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.7 deg | 3.43 | mm | 0.0686 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 1.57212): printed bf 1.51 is from surface 11 with the plano
  aspheric element 12-13 counted geometrically and only the IR filter (surf 14) as t/n
  (0.204+0.322+0.115+0.21/1.517+0.729=1.508); the program's definition does not match this.
