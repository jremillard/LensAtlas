# Miniature camera lens, 4 elements, 2.21 mm, f/2.19

- lens: US8976464B2/example-2
- source: US8976464B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.21
- f_number: 2.19
- half_field_deg: 33.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 2.21 mm at f/2.19, with a half field of 33.9 degrees.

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
- Half field: 33.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 1.483 | 0.49 | 1.5346 / 56.16 | 1 in the patent, element 1, asphere |
| 3 | -1.8 | 0.09 | air | 2 in the patent, asphere |
| 4 | -2.471 | 0.245 | 1.6355 / 23.91 | 3 in the patent, element 2, asphere |
| 5 | 5 | 0.271 | air | 4 in the patent, asphere |
| 6 | -1.054 | 0.46 | 1.5346 / 56.16 | 5 in the patent, element 3, asphere |
| 7 | -0.573 | 0.027 | air | 6 in the patent, asphere |
| 8 | 1.203 | 0.363 | 1.5346 / 56.16 | 7 in the patent, element 4, asphere |
| 9 | 0.533 | 0.25 | air | 8 in the patent, asphere |
| 10 | infinity | 0.3 | 1.5168 / 64.2 | 9 in the patent |
| 11 | infinity | 0.594 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.632E-02 | -2.367E-01 | -3.804E-02 | -1.922E+00 | 2.162E+00 | 0 | 0 |
| 3 | 0 | 6.521E-01 | -4.266E+00 | 9.279E+00 | -7.375E+00 | 0 | 0 | 0 |
| 4 | 0 | 1.297E+00 | -8.803E+00 | 2.153E+01 | -1.696E+01 | -2.775E-01 | 0 | 0 |
| 5 | 0 | 1.217E+00 | -6.169E+00 | 1.287E+01 | -1.302E+01 | 6.02E+00 | 0 | 0 |
| 6 | 0 | 1.645E+00 | -2.527E+00 | 2.231E+00 | -2.183E+00 | 2.579E+00 | 0 | 0 |
| 7 | -4.387 | -4.573E-01 | 2.43E+00 | -4.456E+00 | 4.219E+00 | -1.003E+00 | -2.34E-01 | 0 |
| 8 | 0 | -8.876E-01 | 1.222E+00 | -1.654E+00 | 1.17E+00 | -3.217E-01 | 0 | 0 |
| 9 | -5.516 | -3.642E-01 | 4.722E-01 | -5.1E-01 | 2.35E-01 | 2.483E-02 | -6.523E-02 | 1.786E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.21 | mm | 0.00884 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.9 deg | 1.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
