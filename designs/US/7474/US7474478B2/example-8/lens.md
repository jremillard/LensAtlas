# Miniature camera lens, 4 elements, 4.67 mm, f/2.88

- lens: US7474478B2/example-8
- source: US7474478B2
- example: Example 8, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.67
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 4.67 mm at f/2.88.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.49 | 1.03 | 1.5318 / 56 | element 1, asphere |
| 2 | -4.97 | 0.1 | air | asphere |
| 3 | 11.11 | 0.56 | 1.63219 / 23.4 | element 2, asphere |
| 4 | 1.98 | 0.66 | air | asphere |
| 5 | -14.02 | 1.16 | 1.5318 / 56 | element 3, asphere |
| 6 | -1.52 | 0.1 | air | asphere |
| 7 | 4.41 | 0.74 | 1.5318 / 56 | element 4, asphere |
| 8 | 1.28 | 0.6 | air | asphere |
| 9 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.803913 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.188507 | -8.78966E-03 | 7.44883E-03 | -1.37491E-02 | 5.61078E-03 | 0 |
| 2 | -8.0501 | 3.48385E-03 | -5.87918E-03 | 7.00736E-03 | -5.10709E-03 | 0 |
| 3 | -10.6883 | -3.89002E-02 | 8.35464E-03 | 1.56862E-02 | -8.99781E-03 | 0 |
| 4 | -1.58996 | -2.77053E-02 | 1.21198E-02 | 4.06236E-03 | -3.95199E-04 | -7.56156E-04 |
| 5 | -27.8548 | 4.66062E-02 | -2.5674E-02 | 8.48231E-03 | -1.05148E-03 | 2.81794E-05 |
| 6 | -5.11978 | -2.24273E-02 | 1.17612E-02 | -3.12676E-03 | 1.28832E-03 | -1.76056E-04 |
| 7 | -0.452158 | -8.86045E-02 | 1.78156E-02 | -7.67204E-04 | -9.87391E-05 | 7.38922E-06 |
| 8 | -5.90232 | -5.47157E-02 | 1.16509E-02 | -1.98266E-03 | 2.01349E-04 | -8.49779E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.67 | mm | 0.0187 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.8 | mm | 0.051 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Image height 2.815 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
