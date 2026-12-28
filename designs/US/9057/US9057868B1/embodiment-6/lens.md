# Miniature camera lens, 5 elements, 2.96 mm, f/2.06

- lens: US9057868B1/embodiment-6
- source: US9057868B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.96
- f_number: 2.06
- half_field_deg: 43.94
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by GLORY SCIENCE CO., LTD. from the patent "Optical lens system". It has 5
elements and 10 aspheric surfaces. The focal length is 2.96 mm at f/2.06, with a half field of 43.94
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
- Half field: 43.94 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 2.22 | 0.42 | 1.544 / 56.5 | element 1, asphere |
| 3 | 26.14 | 0.27 | air | asphere |
| 4 | 5.34 | 0.23 | 1.642 / 22 | element 2, asphere |
| 5 | 2.35 | 0.12 | air | asphere |
| 6 | 2.8 | 0.38 | 1.544 / 56.5 | element 3, asphere |
| 7 | 4.73 | 0.35 | air | asphere |
| 8 | -2.91 | 0.57 | 1.544 / 56.5 | element 4, asphere |
| 9 | -0.79 | 0.03 | air | asphere |
| 10 | 2.05 | 0.52 | 1.544 / 56.5 | element 5, asphere |
| 11 | 0.67 | 0.45 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.0575 | 1.2719E-02 | -7.6617E-02 | -4.2843E-03 | -9.1368E-02 | 1.4771E-02 | -1.5473E-02 | 0 |
| 3 | 90 | -1.1354E-01 | -8.7853E-02 | -3.8701E-02 | 1.1762E-01 | -1.7923E-01 | 8.5673E-02 | 0 |
| 4 | 21.232 | -1.8161E-01 | 2.1847E-02 | -1.7206E-01 | 1.196E-01 | 2.1941E-01 | -1.6986E-01 | 0 |
| 5 | -23.131 | 1.9359E-02 | -5.1111E-02 | 4.9591E-03 | 2.7854E-02 | -7.8211E-03 | -3.2832E-03 | 0 |
| 6 | -16.972 | -1.1475E-01 | 7.8135E-02 | -6.5586E-03 | -1.7908E-02 | -1.5903E-02 | 1.7365E-02 | 0 |
| 7 | -6.3411 | -9.5257E-02 | -1.5672E-02 | -1.9896E-02 | 1.0331E-03 | -2.1161E-03 | 8.3936E-03 | 0 |
| 8 | 4.3311 | 1.6972E-01 | -6.5162E-02 | 2.3824E-02 | -1.8119E-02 | -2.552E-05 | 6.4003E-03 | -8.4688E-04 |
| 9 | -3.456 | -7.4748E-02 | 7.6037E-02 | -5.5904E-03 | 5.2673E-03 | -1.7747E-03 | -2.6065E-03 | 7.8265E-04 |
| 10 | -8.4886 | -1.0877E-01 | 1.9405E-02 | -3.767E-04 | 1.1402E-03 | -3.4071E-04 | -2.7917E-05 | 1.8316E-05 |
| 11 | -4.4307 | -8.2872E-02 | 3.232E-02 | -1.0473E-02 | 2.0488E-03 | -1.5679E-04 | -2.2865E-05 | 6.0687E-06 |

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
| 10 | -1.7362E-06 |
| 11 | -3.8863E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.96 | mm | 0.0118 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.43 | mm | 0.0354 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.74 | mm | 0.0539 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.84 | mm | 0.0947 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.84 | mm | 0.0147 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.13 | mm | 0.017 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated 1.82087): printed 1.84, calc 1.82; within/near the
  sensitivity of the steep element to the 2-decimal radii.
- **Doubtful value** `f_element5` (calculated -2.10966): printed -2.13, calc -2.11; within/near the
  sensitivity of the steep element to the 2-decimal radii.
