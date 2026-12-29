# Zoom lens, 6 elements, 10 to 11.98 mm, f/2.4 to 2.68

- lens: US9261687B2/example-1
- source: US9261687B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 11.98
- f_number: 2.4 to 2.68
- half_field_deg: 29.9 to 25.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system for
projection and projection-type display apparatus". It has 6 elements and 2 aspheric surfaces. The
focal length is 10 to 11.98 mm at f/2.4 to 2.68, with a half field of 29.9 to 25.4 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 10 | 2.4 | 29.9 | 23.571 | 10.917 | 0.430229 |
| 2 | 10.99 | 2.54 | 27.5 | 20.34 | 11.613 | 0.415334 |
| 3 | 11.98 | 2.68 | 25.4 | 17.647 | 12.31 | 0.398132 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.534 | 2.729 | 1.491 / 57.58 | element 1, asphere |
| 2 | -18.484 | 1.405 | air | asphere |
| 3 | -62.191 | 1.092 | 1.58913 / 61.14 | element 2 |
| 4 | 18.471 | d4 | air |  |
| 5 | 25.493 | 3.224 | 1.62299 / 58.16 | element 3 |
| 6 | -53.442 | 0.272 | air |  |
| 7 | 11.368 | 3.411 | 1.7725 / 49.6 | element 4 |
| 8 | 33.466 | 2.971 | air |  |
| 9 | -26.923 | 2.388 | 1.80518 / 25.42 | element 5 |
| 10 | 8.248 | 0.645 | air |  |
| 11 | 16.358 | 3.412 | 1.7725 / 49.6 | element 6 |
| 12 | -13.212 | d12 | air |  |
| 13 | infinity | 0.716 | 1.51633 / 64.14 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 3.105476E-04 | -1.068407E-05 | -9.625388E-07 | 1.768073E-07 | -1.405181E-08 | 5.664081E-10 | -4.305602E-12 |
| 2 | -1 | 3.606347E-04 | -3.472355E-05 | 4.084009E-06 | -2.783896E-07 | 3.052325E-09 | 3.735244E-10 | 9.564358E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.818 | mm | 0.0473 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.99 | mm | 0.044 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.499 | mm | 0.05 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 11.98 | mm | 0.0479 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 13.179 | mm | 0.0527 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants.
