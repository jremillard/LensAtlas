# Miniature camera lens, 4 elements, 2.18 mm, f/2.6

- lens: US8422146B1/embodiment-1
- source: US8422146B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.18
- f_number: 2.6
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Imaging lens assembly". It has
4 elements and 8 aspheric surfaces. The focal length is 2.18 mm at f/2.6, with a half field of 36.3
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
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.042 | air | stop |
| 2 | 1.24564 | 0.407 | 1.544 / 55.9 | element 1, asphere |
| 3 | -12.6583 | 0.246 | air | asphere |
| 4 | -2.84421 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 10.1734 | 0.18 | air | asphere |
| 6 | -2.26251 | 0.547 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.46824 | 0.098 | air | asphere |
| 8 | -30.6554 | 0.308 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.57489 | 0.5 | air | asphere |
| 10 | infinity | 0.15 | 1.517 / 64.2 |  |
| 11 | infinity | 0.256 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.565228 | -3.9615E-02 | -7.70707E-01 | 3.82589E+00 | -1.45816E+01 | -2.51407E+00 | -2.54034E-02 | 0 |
| 3 | -30 | -3.44468E-01 | -1.19127E+00 | 1.81393E+00 | -5.46872E+00 | -3.46778E-01 | -8.48793E+00 | 0 |
| 4 | 8.57049 | -5.12884E-01 | -2.07815E+00 | 1.51369E+00 | 9.14414E+00 | -1.35906E+00 | 0 | 0 |
| 5 | -1 | -1.59713E-02 | -6.81873E-01 | -1.25876E+00 | 6.29789E+00 | -3.80351E+00 | 0 | 0 |
| 6 | 1.45947 | 1.64028E-01 | 3.98271E-01 | 1.7511E+00 | -1.35527E+01 | 2.70578E+01 | -1.52233E+01 | -3.68859E+00 |
| 7 | -3.11643 | -5.98585E-01 | 1.20339E+00 | -9.5175E-01 | 9.56768E-01 | 1.52342E+00 | -1.41962E+00 | -9.44347E-01 |
| 8 | -1 | -1.6678E-01 | -4.41683E-02 | 2.88529E-01 | -1.62456E-01 | -2.50769E-03 | 2.37794E-02 | -4.88725E-03 |
| 9 | -6.68253 | -3.21495E-01 | 3.32552E-01 | -3.22557E-01 | 2.20614E-01 | -9.35965E-02 | 2.07664E-02 | -1.60634E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.18 | mm | 0.00872 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.11 | mm | 0.0169 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.45 | mm | 0.0276 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.98 | mm | 0.00784 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.03 | mm | 0.00824 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
