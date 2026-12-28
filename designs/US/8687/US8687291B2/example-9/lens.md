# Telephoto lens, 17 elements, 488.99 mm, f/5.7

- lens: US8687291B2/example-9
- source: US8687291B2
- example: Numerical Example 9, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 488.99
- f_number: 5.7
- half_field_deg: 2.53
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus". It has 17 elements and one aspheric surface. The focal length is 488.99 mm at f/5.7,
with a half field of 2.53 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.53 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1060.812 | 7.87 | 1.43387 / 95.1 | element 1, asphere |
| 2 | -174.666 | 0.1 | air |  |
| 3 | 70.309 | 11.38 | 1.43387 / 95.1 | element 2 |
| 4 | 223.604 | 51.18 | air |  |
| 5 | 91.679 | 3.7 | 1.804 / 46.6 | element 3 |
| 6 | 29.991 | 6.82 | 1.43387 / 95.1 | element 4 |
| 7 | 59.574 | 2 | air |  |
| 8 | 36.875 | 8.07 | 1.43387 / 95.1 | element 5 |
| 9 | -446.247 | 2 | air |  |
| 10 | -1295.347 | 2.5 | 1.60311 / 60.6 | element 6 |
| 11 | 54.53 | 39.9 | air |  |
| 12 | infinity | 11 | air | stop |
| 13 | 167.281 | 3.33 | 1.51742 / 52.4 | element 7 |
| 14 | -64.161 | 1 | air |  |
| 15 | 95.024 | 3.3 | 1.62588 / 35.7 | element 8 |
| 16 | -52.904 | 2 | 1.8061 / 33.3 | element 9 |
| 17 | 52.977 | 4.29 | air |  |
| 18 | 102.69 | 3.57 | 1.80518 / 25.4 | element 10 |
| 19 | -40.53 | 1.61 | 1.7725 / 49.6 | element 11 |
| 20 | 48.97 | 2.16 | air |  |
| 21 | -312.56 | 1.5 | 1.883 / 40.8 | element 12 |
| 22 | 56.932 | 3 | air |  |
| 23 | 53.955 | 4.54 | 1.6668 / 33 | element 13 |
| 24 | -90.74 | 7.61 | air |  |
| 25 | -45.334 | 2 | 1.59282 / 68.6 | element 14 |
| 26 | 23.149 | 6.95 | 1.6134 / 44.3 | element 15 |
| 27 | -606.529 | 6.3 | air |  |
| 28 | 75.876 | 8.81 | 1.65412 / 39.7 | element 16 |
| 29 | -30.138 | 1.8 | 1.80809 / 22.8 | element 17 |
| 30 | -182.472 | 2.5 | air |  |
| 31 | infinity | 2.2 | 1.51633 / 64.1 |  |
| 32 | infinity | 65.090928 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -407.013 | -6.54214E-08 | -8.69411E-12 | 1.87393E-15 | -4.20368E-19 | 5.23053E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 488.99 | mm | 1.96 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 65.01 | mm | 0.26 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.53 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
