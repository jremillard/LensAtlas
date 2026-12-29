# Miniature camera lens, 4 elements, 4.383 mm, f/2.8

- lens: US7646552B2/embodiment-3
- source: US7646552B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.383
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Subminiature imaging
optical system". It has 4 elements and 8 aspheric surfaces. The focal length is 4.383 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.68 | 0.747 | 1.571 / 63.1 | element 1, asphere |
| 2 | -9.36 | 0.08 | air | asphere |
| 3 | -10.978 | 0.38 | 1.614 / 25.6 | element 2, asphere |
| 4 | 4.397 | 0.774 | air | asphere |
| 5 | -1.464 | 0.4 | 1.744 / 28 | element 3, asphere |
| 6 | -1.635 | 0.265 | air | asphere |
| 7 | 2.649 | 0.835 | 1.544 / 56.1 | element 4, asphere |
| 8 | 1.868 | 0.3 | air | asphere |
| 9 | infinity | 0.145 | 1.517 / 64.2 |  |
| 10 | infinity | 0.945 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.2067 | 1.1834E-02 | -4.7335E-03 | -5.1405E-02 | 5.4802E-02 | -5.7717E-02 | 0 |
| 2 | 15 | -3.1159E-02 | -7.1445E-02 | -1.6981E-02 | 8.6741E-02 | -6.2346E-02 | 0 |
| 3 | 0 | 6.1932E-02 | -9.3989E-02 | 3.8195E-02 | 1.1157E-01 | -6.8592E-02 | 0 |
| 4 | 10.471 | 9.3357E-02 | -3.4301E-02 | 8.9446E-03 | 3.6636E-02 | 1.165E-02 | 0 |
| 5 | -7.3288 | -1.581E-01 | 1.8967E-02 | -7.1613E-02 | 9.1624E-02 | -5.8993E-02 | 0 |
| 6 | -0.55331 | 9.156E-03 | -2.966E-02 | 1.5417E-02 | 3.1789E-03 | 9.3646E-04 | 0 |
| 7 | -21.78 | -1.0012E-01 | 3.0636E-02 | -4.7768E-03 | 4.3308E-04 | -9.7167E-06 | -1.5359E-06 |
| 8 | -10.059 | -5.6743E-02 | 1.1709E-02 | -2.7393E-03 | 3.0524E-04 | -1.038E-05 | -1.1672E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3827 | mm | 0.0175 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
