# Zoom lens, 13 elements, 1 to 19.87 mm, f/2.85 to 5.86

- lens: US7715112B2/example-7
- source: US7715112B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 19.87
- f_number: 2.85 to 5.86
- half_field_deg: 36.3 to 2.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 13 elements and one aspheric surface. The focal length is 1 to 19.87 mm
at f/2.85 to 5.86, with a half field of 36.3 to 2.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.74.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.85 | 36.3 | 0.15 | 8.24 | 1.56 | 1.07 | 0.638989 |
| 2 | 7.77 | 3.75 | not given | 6.66 | 1.15 | 2.24 | 2.64 | 0.64777 |
| 3 | 19.87 | 5.86 | 2.12 | 7.88 | 0.35 | 7.7 | 0.3 | 0.679641 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.616 | 0.38 | 1.8061 / 33.3 | element 1 |
| 2 | 7.075 | 1.21 | 1.496999 / 81.5 | element 2 |
| 3 | 173.509 | 0.02 | air |  |
| 4 | 6.966 | 0.8 | 1.603112 / 60.6 | element 3 |
| 5 | 27.466 | d5 | air |  |
| 6 | 10.765 | 0.21 | 1.882997 / 40.8 | element 4 |
| 7 | 2.023 | 0.78 | air |  |
| 8 | 12.065 | 0.16 | 1.882997 / 40.8 | element 5 |
| 9 | 3.084 | 0.75 | air |  |
| 10 | -6.569 | 0.14 | 1.834 / 37.2 | element 6 |
| 11 | 185.126 | 0.02 | air |  |
| 12 | 5.423 | 0.48 | 1.92286 / 18.9 | element 7 |
| 13 | -24.794 | d13 | air |  |
| 14 | infinity | 0.27 | air | stop |
| 15 | 1.994 | 0.63 | 1.6935 / 53.2 | element 8, asphere |
| 16 | 11.713 | 0.35 | air |  |
| 17 | 3.422 | 0.2 | 1.8061 / 33.3 | element 9 |
| 18 | 1.867 | 0.09 | air |  |
| 19 | 3.666 | 0.12 | 2.0033 / 28.3 | element 10 |
| 20 | 1.344 | 0.45 | 1.743997 / 44.8 | element 11 |
| 21 | -57.563 | d21 | air |  |
| 22 | 4.406 | 0.53 | 1.743198 / 49.3 | element 12 |
| 23 | -4.213 | 0.1 | 1.688931 / 31.1 | element 13 |
| 24 | 14.312 | d24 | air |  |
| 25 | infinity | 0.14 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0.0237811 | -8.54193E-03 | -1.72413E-03 | 2.00566E-04 | -3.48028E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.8 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.3 deg, position 1 | 0.74 | mm | 0.0148 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 7.77 | mm | 0.0311 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.37 | mm | 0.0135 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 19.87 | mm | 0.0795 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.02 | mm | 0.00994 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, aspheric
  terms.
- **Doubtful value** `ih_1` (calculated 0.700319): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 1.07197): paraxial data give 1.072 at tele against printed
  BF 1.02 (rounded table values).
- Field: the patent prints this height for every position. The angles that it prints beside it are
  those of example 6.
