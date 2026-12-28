# Miniature camera lens, 3 elements, 2.89 mm, f/2.88

- lens: US7602560B2/example-8
- source: US7602560B2
- example: Example 8, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.89
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 3 elements and 6 aspheric surfaces. The focal length
is 2.89 mm at f/2.88.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop in the patent, stop |
| 2 | 0.86 | 0.63 | 1.58913 / 61.2 | 1 in the patent, element 1, asphere |
| 3 | 1.54 | 0.3 | air | 2 in the patent, asphere |
| 4 | -7.13 | 0.51 | 1.80518 / 25.4 | 3 in the patent, element 2, asphere |
| 5 | 3.839 | 0.2 | air | 4 in the patent, asphere |
| 6 | 1.623 | 0.82 | 1.58913 / 61.2 | 5 in the patent, element 3, asphere |
| 7 | 2.862 | 0.3 | air | 6 in the patent, asphere |
| 8 | infinity | 0.4 | 1.51633 / 64.1 | 7 in the patent |
| 9 | infinity | 0.183759 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.5832 | 3.1248E-01 | 4.8248E-01 | -1.334E+00 | 3.0624E+00 | -2.2581E-01 | 0 |
| 3 | 6.7597 | 1.4816E-02 | -7.8421E-01 | 8.0555E+00 | -3.935E+01 | 7.2728E+01 | 0 |
| 4 | 30 | -3.0893E-01 | -7.3004E-01 | 4.8842E+00 | -1.4599E+01 | 3.63E+00 | 0 |
| 5 | 8.2848 | -5.9164E-01 | 1.0109E+00 | -1.0457E+00 | 5.5447E-01 | -1.4001E-01 | 0 |
| 6 | -8.7543 | -3.9437E-01 | 2.6391E-01 | -5.4467E-03 | -5.3116E-02 | 1.4349E-02 | -6.3186E-04 |
| 7 | -14.342 | -1.2573E-01 | -2.03E-02 | 2.9277E-02 | -1.1223E-02 | 1.5708E-03 | -4.0279E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.89 | mm | 0.0116 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.18 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Image height 1.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, number of surfaces.
