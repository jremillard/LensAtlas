# Camera lens, 10 elements, 49.1 mm, f/1.45

- lens: US9541746B2/example-1
- source: US9541746B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 49.1
- f_number: 1.45
- half_field_deg: 23.78
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 10 elements and 3 aspheric surfaces. The focal length is 49.1 mm at f/1.45,
with a half field of 23.78 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.78 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -310.269 | 4.18 | 1.854 / 40.4 | element 1 |
| 2 | -54.71 | 2.83 | air | asphere |
| 3 | -51.86 | 1.3 | 1.85478 / 24.8 | element 2 |
| 4 | -265.838 | 1.42 | air |  |
| 5 | 57.252 | 6.42 | 1.7725 / 49.6 | element 3 |
| 6 | -68.478 | 0.51 | air | asphere |
| 7 | -511.783 | 1.1 | 1.60311 / 60.6 | element 4 |
| 8 | 23.785 | 1.99 | 1.80809 / 22.8 | element 5 |
| 9 | 28.769 | 11.24 | air |  |
| 10 | infinity | 0.7 | air | stop |
| 11 | 71.034 | 5.4 | 1.883 / 40.8 | element 6 |
| 12 | -33.098 | 1.2 | 1.60342 / 38 | element 7 |
| 13 | 29.672 | 7.62 | air |  |
| 14 | -17.914 | 1.5 | 1.85478 / 24.8 | element 8 |
| 15 | 69.881 | 6.87 | 1.883 / 40.8 | element 9 |
| 16 | -32.303 | 0.15 | air |  |
| 17 | 144.375 | 7.62 | 1.854 / 40.4 | element 10 |
| 18 | -35.185 | 38.1 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 4.1582E-06 | -2.66397E-09 | 1.63206E-12 | -3.42288E-17 |
| 6 | 0 | -3.12237E-07 | 5.76283E-09 | -8.37899E-12 | 4.69602E-15 |
| 18 | 0 | 3.65767E-06 | 1.15138E-09 | 2.4105E-12 | -1.89551E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.1 | mm | 0.196 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.1 | mm | 0.152 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.78 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
