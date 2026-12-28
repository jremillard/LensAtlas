# Miniature camera lens, 5 elements, 2.96 mm, f/2.05

- lens: US9057868B1/embodiment-8
- source: US9057868B1
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.96
- f_number: 2.05
- half_field_deg: 44.02
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by GLORY SCIENCE CO., LTD. from the patent "Optical lens system". It has 5
elements and 10 aspheric surfaces. The focal length is 2.96 mm at f/2.05, with a half field of 44.02
degrees.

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
- Half field: 44.02 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.13 | air | stop |
| 2 | 1.91 | 0.37 | 1.544 / 56.5 | element 1, asphere |
| 3 | 3.96 | 0.28 | air | asphere |
| 4 | 3.9 | 0.24 | 1.642 / 22 | element 2, asphere |
| 5 | 1.87 | 0.07 | air | asphere |
| 6 | 2.26 | 0.42 | 1.544 / 56.5 | element 3, asphere |
| 7 | 14.08 | 0.43 | air | asphere |
| 8 | -2.73 | 0.58 | 1.544 / 56.5 | element 4, asphere |
| 9 | -0.82 | 0.03 | air | asphere |
| 10 | 2 | 0.54 | 1.544 / 56.5 | element 5, asphere |
| 11 | 0.68 | 0.49 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.322 | 5.6627E-02 | 4.6889E-02 | -3.4957E-01 | 6.4151E-01 | -5.2642E-01 | -8.1936E-03 | 0 |
| 3 | 9.0346 | -1.1134E-01 | 2.4916E-02 | -3.471E-01 | 4.6219E-01 | -4.4133E-01 | 4.5367E-02 | 0 |
| 4 | 14.783 | -3.6132E-01 | 1.2928E-01 | -3.9709E-01 | 1.8111E-01 | -1.2826E-01 | 6.0881E-02 | 0 |
| 5 | -18.529 | -7.4377E-02 | -3.5593E-02 | -3.9444E-02 | -8.8142E-04 | 3.2147E-02 | -1.1613E-02 | 0 |
| 6 | -22.949 | 5.1061E-02 | 2.3072E-02 | -4.5985E-02 | 5.8832E-03 | 2.1272E-02 | -1.3319E-02 | 0 |
| 7 | -80 | -1.3372E-02 | 1.1915E-02 | -1.1106E-02 | 1.7444E-02 | -1.42E-02 | 2.3289E-03 | 0 |
| 8 | 3.162 | 1.4676E-01 | -1.3638E-01 | 1.4037E-01 | -6.5616E-02 | -1.4902E-05 | 8.0558E-03 | -4.0667E-04 |
| 9 | -3.456 | -1.0651E-01 | 7.567E-02 | -3.089E-02 | 2.4037E-02 | 6.095E-04 | -3.7277E-03 | 3.7583E-04 |
| 10 | -10.764 | -9.7755E-02 | 1.6499E-02 | -3.4301E-04 | 7.3212E-04 | -1.9896E-04 | -1.4783E-05 | 8.7955E-06 |
| 11 | -4.2786 | -7.3042E-02 | 2.5778E-02 | -7.4867E-03 | 1.3193E-03 | -9.1559E-05 | -1.2108E-05 | 2.9142E-06 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | -7.5602E-07 |
| 11 | -1.6923E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.96 | mm | 0.0118 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.36 | mm | 0.0509 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.84 | mm | 0.0467 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.89 | mm | 0.0391 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.96 | mm | 0.0157 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.24 | mm | 0.0179 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated -2.2129): printed -2.24, calc -2.21; within/near the
  sensitivity of the steep element to the 2-decimal radii.
