# Camera lens, 12 elements, 83.3 mm, f/1.24

- lens: US10379325B2/example-4
- source: US10379325B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 83.3
- f_number: 1.24
- half_field_deg: 14.56
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the same". It has 12 elements and 2 aspheric surfaces. The focal length is 83.3 mm at
f/1.24, with a half field of 14.56 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.56 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.201 | 4.81 | 1.90043 / 37.37 | element 1 |
| 2 | 148.986 | 1 | air |  |
| 3 | 66.353 | 11.54 | 1.43875 / 94.93 | element 2 |
| 4 | -632.509 | 0.14 | air |  |
| 5 | -1414.424 | 2.4 | 1.62606 / 39.09 | element 3 |
| 6 | 69.003 | 11.05 | air |  |
| 7 | 59.918 | 5.91 | 1.90043 / 37.37 | element 4 |
| 8 | 147.457 | 0.15 | air |  |
| 9 | 37.666 | 10.38 | 1.59522 / 67.74 | element 5 |
| 10 | 164.39 | 1.8 | air |  |
| 11 | 176.546 | 2.37 | 1.6546 / 37.95 | element 6 |
| 12 | 22.719 | 10.92 | air |  |
| 13 | infinity | 6.68 | air | stop |
| 14 | -36.132 | 1.36 | 1.6869 / 35 | element 7 |
| 15 | 42.732 | 12.48 | 1.883 / 40.76 | element 8 |
| 16 | -37.34 | 0.98 | air |  |
| 17 | -32.889 | 1.35 | 1.72439 / 32.05 | element 9 |
| 18 | 76.992 | 8.48 | 1.76385 / 48.51 | element 10 |
| 19 | -71.354 | 0.15 | air |  |
| 20 | 1571.279 | 5.37 | 1.88202 / 37.22 | element 11, asphere |
| 21 | -75.713 | 1.53 | air | asphere |
| 22 | 24017.317 | 2.21 | 1.95375 / 32.32 | element 12 |
| 23 | -437.17 | 37.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | -2.29028E-06 | -8.76024E-09 | 1.93054E-11 | -3.50986E-14 |
| 21 | 1.7382 | -9.97607E-07 | -9.31403E-09 | 2.03945E-11 | -3.31404E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 83.3 | mm | 0.333 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37.4 | mm | 0.15 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.56 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
