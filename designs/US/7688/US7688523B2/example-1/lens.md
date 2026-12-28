# Miniature camera lens, 4 elements, 5.7 mm, f/2.88

- lens: US7688523B2/example-1
- source: US7688523B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.7
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens". It has 4
elements and 8 aspheric surfaces. The focal length is 5.7 mm at f/2.88.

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
| 1 | infinity | 0 | air | stop |
| 2 | 2.784 | 1.14 | 1.5318 / 56 | element 1, asphere |
| 3 | -2.998 | 0.08 | air | asphere |
| 4 | -7.95 | 0.43 | 1.583 / 30 | element 2, asphere |
| 5 | 2.776 | 1.26 | air | asphere |
| 6 | 3.909 | 0.74 | 1.583 / 30 | element 3, asphere |
| 7 | 3.506 | 0.66 | air | asphere |
| 8 | 1.639 | 0.88 | 1.5318 / 56 | element 4, asphere |
| 9 | 1.561 | 1 | air | asphere |
| 10 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.418177 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.608738 | -1.78366E-02 | -5.79114E-03 | -4.77552E-03 | 0 | 0 |
| 3 | -8.01419 | -2.48068E-02 | 5.6121E-03 | -5.72821E-03 | 0 | 0 |
| 4 | 3.05973 | -6.31504E-03 | 3.60684E-02 | -1.42816E-02 | 1.91511E-03 | 0 |
| 5 | 1.59232 | -3.85594E-02 | 3.57031E-02 | -1.37702E-02 | 3.64593E-03 | -8.08998E-04 |
| 6 | -3.84979 | -6.79636E-03 | 1.29538E-03 | -9.04145E-04 | 1.15304E-04 | -2.404E-06 |
| 7 | -30 | 4.68503E-03 | -1.16936E-03 | -3.829E-04 | 7.1042E-05 | -3.561E-06 |
| 8 | -4.64748 | -2.54381E-02 | 1.89062E-03 | 2.7271E-05 | -3.963E-06 | -5.6E-08 |
| 9 | -4.31928 | -1.93208E-02 | 1.746E-03 | -1.64924E-04 | 1.4114E-05 | -4.7E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.42 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 3.564 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
