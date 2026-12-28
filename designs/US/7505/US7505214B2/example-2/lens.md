# Camera lens, 12 elements, 7.05 mm, f/1.85

- lens: US7505214B2/example-2
- source: US7505214B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.05
- f_number: 1.85
- half_field_deg: 26.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 7.05 mm at f/1.85, with a
half field of 26.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.313 | 1.4 | 1.84666 / 23.9 | element 1 |
| 2 | 21.579 | 1.2 | 1.69591 / 17.7 | element 2 |
| 3 | 26.702 | 5.4 | 1.48749 / 70.2 | element 3 |
| 4 | -145.649 | 0.2 | air |  |
| 5 | 22.431 | 3.9 | 1.603112 / 60.6 | element 4 |
| 6 | 142.419 | 0.79 | air |  |
| 7 | 67.799 | 0.8 | 1.882997 / 40.8 | element 5 |
| 8 | 7.461 | 3.04 | air |  |
| 9 | -18.478 | 0.65 | 1.48749 / 70.2 | element 6 |
| 10 | 23.37 | 0.8 | air |  |
| 11 | 15.221 | 1.5 | 1.92286 / 18.9 | element 7 |
| 12 | 43.076 | 22.1 | air |  |
| 13 | 11.065 | 3 | 1.6935 / 53.2 | element 8, asphere |
| 14 | 258.471 | 1.46 | air |  |
| 15 | infinity | 2.4 | air | stop |
| 16 | 28.629 | 0.65 | 1.84666 / 23.9 | element 9 |
| 17 | 9.217 | 0.49 | air |  |
| 18 | 19.22 | 2.1 | 1.583126 / 59.4 | element 10, asphere |
| 19 | -107.249 | 5.96 | air |  |
| 20 | 15.414 | 2.8 | 1.834807 / 42.7 | element 11 |
| 21 | -15.151 | 0.6 | 1.84666 / 23.9 | element 12 |
| 22 | -1548.56 | 6 | air |  |
| 23 | infinity | 1.1 | 1.5 / 60 |  |
| 24 | infinity | 0.8 | 1.55 / 70 |  |
| 25 | infinity | 0.73 | air |  |
| 26 | infinity | 0.56 | 1.5 / 60 |  |
| 27 | infinity | 2.870639 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.563151 | -1.42807E-05 | -8.61976E-08 | -9.72875E-10 |
| 18 | 4.82109 | -9.90828E-05 | 1.01528E-07 | -3.9891E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.05 | mm | 0.0282 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
