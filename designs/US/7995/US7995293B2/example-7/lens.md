# Camera lens, 4 elements, 2.54 mm, f/2.88

- lens: US7995293B2/example-7
- source: US7995293B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.54
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image pickup
apparatus, mobile terminal, method for manufacturing image pickup lens, and method for manufacturing
image pickup apparatus". It has 4 elements and 4 aspheric surfaces. The focal length is 2.54 mm at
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
| 1 | 0.932 | 0.35 | 1.514 / 56.5 | element 1, asphere |
| 2 | infinity | 0.4 | 1.52 / 62 | stop |
| 3 | infinity | 0.07 | 1.514 / 56.5 | element 2 |
| 4 | 3.829 | 0.27 | air | asphere |
| 5 | -6.783 | 0.21 | 1.571 / 34.9 | element 3, asphere |
| 6 | infinity | 1.1 | 1.52 / 62 |  |
| 7 | infinity | 0.3 | 1.571 / 34.9 | element 4 |
| 8 | 5.538 | 0.1 | air | asphere |
| 9 | infinity | 0.5 | 1.507 / 63.4 |  |
| 10 | infinity | -0.050033 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.59157 | -2.0813E-01 | 5.0024E+00 | -4.3352E+01 | 2.1352E+02 | -5.5557E+02 | 5.9112E+02 |
| 4 | -1.0621 | 3.5505E-01 | -6.8457E+00 | 5.4226E+01 | -1.5241E+02 | -1.151836049E+02 | 8.600178172E+02 |
| 5 | -26.623 | -7.5482E-01 | 4.3037E+00 | -4.1606E+01 | 2.1062E+02 | -5.7411E+02 | 5.8406E+02 |
| 8 | 6.2791 | -3.3335E-02 | 1.5084E-02 | -6.5061E-02 | 3.2347E-02 | -5.190423E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.54 | mm | 0.0102 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.38 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Image height 1.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, aspheric terms.
