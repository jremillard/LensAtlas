# Camera lens, 12 elements, 7.1 mm, f/1.88

- lens: US7505214B2/example-4
- source: US7505214B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.1
- f_number: 1.88
- half_field_deg: 26.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 7.1 mm at f/1.88, with a
half field of 26.7 degrees.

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
- Half field: 26.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.853 | 1.4 | 1.84666 / 23.9 | element 1 |
| 2 | 20.369 | 1.25 | 1.63555 / 22.7 | element 2 |
| 3 | 27.638 | 4.85 | 1.48749 / 70.2 | element 3 |
| 4 | -131.563 | 0.2 | air |  |
| 5 | 20.796 | 3.9 | 1.603112 / 60.6 | element 4 |
| 6 | 128.102 | 0.79 | air |  |
| 7 | 86.379 | 0.7 | 1.882997 / 40.8 | element 5 |
| 8 | 7.061 | 2.71 | air |  |
| 9 | -17.32 | 0.67 | 1.48749 / 70.2 | element 6 |
| 10 | 15.281 | 0.84 | air |  |
| 11 | 13.459 | 1.51 | 1.92286 / 18.9 | element 7 |
| 12 | 38.725 | 19.77 | air |  |
| 13 | 11.503 | 3.1 | 1.6935 / 53.2 | element 8, asphere |
| 14 | -78.793 | 1.5 | air |  |
| 15 | infinity | 2.5 | air | stop |
| 16 | 42.214 | 0.6 | 1.84666 / 23.9 | element 9 |
| 17 | 9.101 | 0.55 | air |  |
| 18 | 20.281 | 2.2 | 1.583126 / 59.4 | element 10, asphere |
| 19 | -53.458 | 8.31 | air |  |
| 20 | 15.695 | 2.7 | 1.834807 / 42.7 | element 11 |
| 21 | -15.488 | 0.6 | 1.84666 / 23.9 | element 12 |
| 22 | -259.494 | 2.5 | air |  |
| 23 | infinity | 1.12 | 1.5 / 60 |  |
| 24 | infinity | 0.8 | 1.55 / 70 |  |
| 25 | infinity | 0.73 | air |  |
| 26 | infinity | 0.56 | 1.5 / 60 |  |
| 27 | infinity | 5.930812 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0.129236 | -9.15267E-05 | -7.44722E-07 | -4.48409E-10 |
| 18 | 3.68174 | -3.79563E-05 | 1.3671E-06 | 2.81549E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
