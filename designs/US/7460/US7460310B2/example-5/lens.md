# Camera lens, 7 elements, 7.31 mm, f/2.78

- lens: US7460310B2/example-5
- source: US7460310B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.31
- f_number: 2.78
- half_field_deg: 16.16
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the lens". It has 7 elements and 2 aspheric surfaces. The focal length is 7.31 mm at
f/2.78, with a half field of 16.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.155 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.895 | 1.55 | 1.883 / 40.8 | element 1 |
| 2 | 6.349 | 1.9 | air | asphere |
| 3 | 10.176 | 2 | 1.84666 / 23.9 | element 2 |
| 4 | 22.461 | 18.36 | air |  |
| 5 | infinity | -0.5 | air | stop |
| 6 | 5.18 | 2.45 | 1.8061 / 40.9 | element 3, asphere |
| 7 | -56.885 | 0.18 | air |  |
| 8 | -44.837 | 0.6 | 1.72825 / 28.5 | element 4 |
| 9 | 4.208 | 0.89 | air |  |
| 10 | 11.309 | 0.55 | 1.90136 / 31.6 | element 5 |
| 11 | 7.419 | 1.6 | 1.63854 / 55.4 | element 6 |
| 12 | -22.348 | 7.13 | air |  |
| 13 | 22.105 | 1.75 | 1.48749 / 70.2 | element 7 |
| 14 | 300 | 3.59 | air |  |
| 15 | infinity | 1 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.46877 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.03494 | 2.12749E-04 | 2.87627E-06 | -5.79135E-08 | 7.53642E-10 |
| 6 | -0.360747 | -2.17817E-05 | 1.52245E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.31 | mm | 0.0292 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
