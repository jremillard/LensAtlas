# Miniature camera lens, 5 elements, 5.9 mm, f/2.6

- lens: US9823449B1/embodiment-5
- source: US9823449B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.9
- f_number: 2.6
- half_field_deg: 20.89
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Optical telephoto imaging lens".
It has 5 elements and 10 aspheric surfaces. The focal length is 5.9 mm at f/2.6, with a half field
of 20.89 degrees.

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
- Half field: 20.89 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4 | 1.08 | 1.515 / 57 | element 1, asphere |
| 2 | -4.37 | 0.07 | air | asphere |
| 3 | -4.6 | 0.23 | 1.615 / 25 | element 2, asphere |
| 4 | 2.99 | 0.17 | air | asphere |
| 5 | infinity | 0.53 | air | stop |
| 6 | 7.91 | 0.23 | 1.545 / 56 | element 3, asphere |
| 7 | 5.27 | 0.91 | air | asphere |
| 8 | -6.81 | 0.25 | 1.545 / 56 | element 4, asphere |
| 9 | 6.27 | 0.24 | air | asphere |
| 10 | -23.72 | 0.74 | 1.633 / 23 | element 5, asphere |
| 11 | -20.95 | 0.27 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.58732 | 2.5692E-02 | 8.349E-03 | 7.2297E-03 | -1.8779E-03 | 1.3609E-03 | 7.6336E-04 | 0 |
| 2 | 8.2531 | 1.2985E-01 | -8.6917E-02 | 8.1045E-02 | -5.0788E-02 | 1.4639E-02 | 0 | 0 |
| 3 | -4.512 | 4.9161E-02 | 2.1254E-02 | -3.0069E-02 | 1.4132E-02 | 1.1531E-03 | 0 | 0 |
| 4 | -10 | 1.2739E-02 | 1.2162E-01 | 1.1759E-01 | -4.1232E-01 | 4.8813E-01 | -2.4355E-02 | 0 |
| 6 | 7.5231 | -2.2463E-01 | 1.7012E-01 | -2.731E-01 | 4.2793E-01 | -3.1393E-02 | -1.9988E-01 | 0 |
| 7 | -12.345 | -1.4955E-01 | 1.644E-01 | -2.3204E-01 | 4.3961E-01 | -3.0676E-01 | 6.7382E-02 | 0 |
| 8 | 12.317 | -1.1925E-01 | -1.6357E-01 | 2.4355E-01 | -2.0889E-01 | 9.3651E-02 | -1.9744E-02 | 0 |
| 9 | -41.056 | -1.3694E-02 | -1.4655E-01 | 1.7228E-01 | -1.1071E-01 | 3.5971E-02 | -5.2263E-03 | 1.2526E-04 |
| 10 | -30 | 2.1519E-03 | 7.884E-04 | -5.4721E-04 | -1.4627E-03 | 2.3987E-04 | 1.8521E-05 | 0 |
| 11 | -20 | -9.5332E-02 | 3.6875E-02 | -1.0355E-02 | 2.3578E-03 | -4.9212E-04 | 4.3402E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.9 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.2 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.91 | mm | 0.0233 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -30.02 | mm | 0.24 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.96 | mm | 0.0477 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 256.6 | mm | 2.05 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
