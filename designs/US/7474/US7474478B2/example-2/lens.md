# Miniature camera lens, 4 elements, 4.8 mm, f/2.88

- lens: US7474478B2/example-2
- source: US7474478B2
- example: Example 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.8
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 4.8 mm at f/2.88.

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
| 1 | 2.757 | 0.95 | 1.58913 / 61.2 | element 1, asphere |
| 2 | -8.678 | 0.1 | air | asphere |
| 3 | 5.793 | 0.56 | 1.583 / 30 | element 2, asphere |
| 4 | 1.887 | 0.7 | air | asphere |
| 5 | -10.156 | 1.18 | 1.5318 / 56 | element 3, asphere |
| 6 | -1.398 | 0.26 | air | asphere |
| 7 | -123.873 | 0.73 | 1.5318 / 56 | element 4, asphere |
| 8 | 1.681 | 0.7 | air | asphere |
| 9 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.62041 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 3.16469 | -2.12081E-02 | -1.43118E-02 | 1.16377E-02 | -1.05943E-02 | 0 |
| 2 | -28.5101 | 1.31557E-02 | -1.33047E-02 | 2.34984E-02 | -1.36327E-02 | 0 |
| 3 | 4.2398 | -1.49687E-02 | -1.06142E-02 | 2.9446E-02 | -1.38061E-02 | 0 |
| 4 | -0.31433 | -2.50576E-02 | -7.50142E-03 | 9.99244E-03 | -1.04369E-04 | -1.3234E-03 |
| 5 | -29.9859 | 2.22154E-02 | 7.40868E-03 | -1.19077E-02 | 5.843E-03 | -1.08504E-03 |
| 6 | -3.98791 | -1.82628E-02 | 1.48695E-02 | -3.30679E-03 | 1.33229E-03 | -2.34428E-04 |
| 7 | 0 | -3.67733E-02 | 7.67427E-03 | -3.77719E-04 | 2.75372E-05 | -4.61185E-06 |
| 8 | -8.82593 | -4.44073E-02 | 8.69524E-03 | -1.43056E-03 | 1.20868E-04 | -3.33437E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.8 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.62 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 2.815 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
