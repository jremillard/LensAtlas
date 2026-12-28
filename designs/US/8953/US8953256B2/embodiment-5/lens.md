# Miniature camera lens, 5 elements, 4.111 mm, f/2.25

- lens: US8953256B2/embodiment-5
- source: US8953256B2
- example: Embodiment 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.111
- f_number: 2.25
- half_field_deg: 34.34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 4.111 mm at f/2.25, with a half field of 34.34
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.812 | 0.624 | 1.5346 / 56.16 | element 1, asphere |
| 2 | -4.538 | 0.088 | air | stop, asphere |
| 3 | -2.083 | 0.28 | 1.6355 / 23.91 | element 2, asphere |
| 4 | -320.118 | 0.096 | air | asphere |
| 5 | 1.393 | 0.28 | 1.6355 / 23.91 | element 3, asphere |
| 6 | 1.614 | 0.698 | air | asphere |
| 7 | -2.464 | 0.726 | 1.5346 / 56.16 | element 4, asphere |
| 8 | -0.976 | 0.065 | air | asphere |
| 9 | -11.549 | 0.646 | 1.5094 / 55.87 | element 5, asphere |
| 10 | 1.389 | 0.3 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.858 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.018 | -6.038E-02 | 2.494E-02 | -1.527E-01 | 1.676E-01 | -1.602E-01 | 4.644E-02 | 6.744E-03 |
| 2 | 0 | 2.219E-02 | -7.983E-02 | 5.781E-02 | -6.438E-02 | 2.955E-02 | 3.578E-02 | -3.084E-02 |
| 3 | 0 | 3.008E-01 | -3.511E-01 | 3.149E-01 | 7.352E-02 | -4.531E-01 | 4.787E-01 | -1.812E-01 |
| 4 | 0 | -8.64E-03 | 7.081E-03 | 1.515E-02 | -1.81E-02 | 7.286E-02 | -4.953E-02 | -5.871E-03 |
| 5 | 0 | -3.056E-01 | 1.194E-01 | -3.386E-01 | 4.971E-01 | -2.594E-01 | 2.912E-02 | -2.117E-03 |
| 6 | 0 | -8.524E-03 | -2.634E-01 | 2.261E-01 | 2.489E-02 | -9.557E-02 | 3.88E-02 | -5.605E-03 |
| 7 | 0 | 2.074E-02 | 4.216E-03 | -3.103E-02 | 1.38E-01 | -1.817E-01 | 1.071E-01 | -2.654E-02 |
| 8 | -0.6298 | 2.653E-01 | -1.895E-01 | 1.494E-01 | -3.43E-02 | 5.378E-04 | -2.241E-03 | 9.631E-04 |
| 9 | 0 | -5.732E-02 | 9.599E-03 | 1.921E-02 | -1.112E-02 | 2.508E-03 | -2.327E-04 | 2.567E-06 |
| 10 | -9.238 | -8.861E-02 | 4.786E-02 | -2.237E-02 | 7.196E-03 | -1.491E-03 | 1.762E-04 | -9.029E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.111 | mm | 0.0164 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.508 | mm | 0.0201 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.583 | mm | 0.0207 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.34 deg | 2.87 | mm | 0.0574 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
