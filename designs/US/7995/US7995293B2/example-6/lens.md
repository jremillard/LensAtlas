# Camera lens, 4 elements, 2.64 mm, f/2.88

- lens: US7995293B2/example-6
- source: US7995293B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.64
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image pickup
apparatus, mobile terminal, method for manufacturing image pickup lens, and method for manufacturing
image pickup apparatus". It has 4 elements and 4 aspheric surfaces. The focal length is 2.64 mm at
f/2.88.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.915 | 0.35 | 1.514 / 56.5 | element 1, asphere |
| 2 | infinity | 0.3 | 1.52 / 62 | stop |
| 3 | infinity | 0.17 | 1.514 / 56.5 | element 2 |
| 4 | 3.087 | 0.31 | air | asphere |
| 5 | -6.096 | 0.2 | 1.571 / 34.9 | element 3, asphere |
| 6 | infinity | 1.1 | 1.52 / 62 |  |
| 7 | infinity | 0.3 | 1.571 / 34.9 | element 4 |
| 8 | 5.576 | 0.09 | air | asphere |
| 9 | infinity | 0.5 | 1.507 / 63.4 |  |
| 10 | infinity | -0.03093 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.6456 | -1.522E-01 | 4.2703E+00 | -3.4077E+01 | 1.5134E+02 | -3.4871E+02 | 3.2787E+02 |
| 4 | -5.919 | 3.9272E-01 | -5.4657E+00 | 4.6511E+01 | -1.4653E+02 | 1.926E+01 | 5.1393E+02 |
| 5 | 28.141 | -6.9873E-01 | 4.7225E+00 | -4.0103E+01 | 1.76433E+02 | -4.1065E+02 | 3.7195E+02 |
| 8 | -30 | -4.1539E-03 | -3.4432E-03 | -4.9522E-02 | 2.6827E-02 | -4.4354E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.64 | mm | 0.0106 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.39 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Image height 1.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, aspheric terms.
