# Zoom lens, 6 elements, 10 to 11.98 mm, f/2.4 to 2.68

- lens: US9261687B2/example-2
- source: US9261687B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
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
| 1 | 10 | 2.4 | 29.9 | 23.33 | 10.914 | 0.429632 |
| 2 | 10.99 | 2.54 | 27.5 | 20.097 | 11.602 | 0.414272 |
| 3 | 11.98 | 2.68 | 25.4 | 17.403 | 12.29 | 0.397425 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.244 | 2.729 | 1.49023 / 57.45 | element 1, asphere |
| 2 | -20.395 | 1.464 | air | asphere |
| 3 | -72.5 | 1.091 | 1.62041 / 60.29 | element 2 |
| 4 | 19.092 | d4 | air |  |
| 5 | 25.204 | 3.411 | 1.71299 / 53.87 | element 3 |
| 6 | -80.731 | 0.273 | air |  |
| 7 | 11.628 | 3.411 | 1.7725 / 49.6 | element 4 |
| 8 | 36.068 | 2.803 | air |  |
| 9 | -26.332 | 2.387 | 1.80518 / 25.42 | element 5 |
| 10 | 8.293 | 0.656 | air |  |
| 11 | 16.739 | 3.41 | 1.7725 / 49.6 | element 6 |
| 12 | -12.876 | d12 | air |  |
| 13 | infinity | 0.716 | 1.51633 / 64.14 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.498982E-04 | -6.695187E-07 | 1.763736E-09 | 2.084136E-12 |
| 2 | 0 | 2.515328E-04 | -3.943301E-07 | -7.688987E-10 | 2.038361E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.817 | mm | 0.0473 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.99 | mm | 0.044 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.489 | mm | 0.05 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 11.98 | mm | 0.0479 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 13.161 | mm | 0.0526 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants.
