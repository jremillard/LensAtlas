# Miniature camera lens, 4 elements, 5.6 mm, f/3.29

- lens: US7474478B2/example-5
- source: US7474478B2
- example: Example 5, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.6
- f_number: 3.29
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 5.6 mm at f/3.29.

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
| 1 | 3 | 0.9 | 1.5318 / 56 | element 1, asphere |
| 2 | -6.861 | 0.22 | air | asphere |
| 3 | 38.621 | 0.6 | 1.583 / 30 | element 2, asphere |
| 4 | 2.2 | 0.48 | air | asphere |
| 5 | 8.96 | 1.18 | 1.5318 / 56 | element 3, asphere |
| 6 | -5.317 | 0.85 | air | asphere |
| 7 | 2.002 | 0.8 | 1.583 / 30 | element 4, asphere |
| 8 | 1.468 | 1 | air | asphere |
| 9 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.53398 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 2.1142 | -1.3617E-02 | -4.1576E-04 | -2.4738E-03 | 0 | 0 |
| 2 | -18.021 | 2.5791E-03 | 4.2206E-03 | 0 | 0 | 0 |
| 3 | -30 | -3.3586E-02 | 2.3989E-02 | -2.9572E-03 | 0 | 0 |
| 4 | -5.0496 | 2.4338E-03 | 4.5761E-03 | 1.5776E-04 | 0 | 0 |
| 5 | 10.684 | 1.0906E-02 | -1.8658E-03 | -1.9652E-04 | 0 | 0 |
| 6 | -2.302 | -1.6615E-02 | 1.2038E-02 | -1.495E-03 | -9.9888E-05 | 1.4589E-05 |
| 7 | -4.8161 | -4.8878E-02 | 6.5756E-03 | -1.3355E-04 | -4.8104E-05 | 2.6638E-06 |
| 8 | -4.0439 | -3.3055E-02 | 4.3797E-03 | -3.9133E-04 | 2.0824E-05 | -6.2316E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.6 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.53 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Image height 3.6 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
