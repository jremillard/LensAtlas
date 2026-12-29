# Zoom lens, 6 elements, 10 to 11.98 mm, f/2.41 to 2.67

- lens: US9261687B2/example-3
- source: US9261687B2
- example: Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 11.98
- f_number: 2.41 to 2.67
- half_field_deg: 29.9 to 25.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system for
projection and projection-type display apparatus". It has 6 elements and 2 aspheric surfaces. The
focal length is 10 to 11.98 mm at f/2.41 to 2.67, with a half field of 29.9 to 25.4 degrees. The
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

| position | focal length | F-number | half field (deg) | d4 | d6 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.41 | 29.9 | 23.226 | 5.511 | 10.948 | 0.42138 |
| 2 | 10.99 | 2.53 | 27.5 | 20.416 | 5.986 | 11.567 | 0.405589 |
| 3 | 11.98 | 2.67 | 25.4 | 18.025 | 6.369 | 12.229 | 0.38917 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.988 | 2.733 | 1.49023 / 57.45 | element 1, asphere |
| 2 | -17.988 | 0.217 | air | asphere |
| 3 | 864.373 | 1.093 | 1.60311 / 60.64 | element 2 |
| 4 | 12.589 | d4 | air |  |
| 5 | 16.807 | 3.276 | 1.72916 / 54.68 | element 3 |
| 6 | -413.092 | d6 | air |  |
| 7 | 10.989 | 3.417 | 1.7725 / 49.6 | element 4 |
| 8 | 40.339 | 0.652 | air |  |
| 9 | -29.099 | 1.601 | 1.80518 / 25.42 | element 5 |
| 10 | 8.193 | 0.654 | air |  |
| 11 | 15.33 | 3.416 | 1.7725 / 49.6 | element 6 |
| 12 | -18.347 | d12 | air |  |
| 13 | infinity | 0.717 | 1.51633 / 64.14 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.365286E-04 | -6.215302E-07 | 1.453875E-09 | 8.570871E-13 |
| 2 | 0 | 2.417881E-04 | -4.888696E-07 | 1.692131E-10 | 6.879883E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.843 | mm | 0.0474 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 10.99 | mm | 0.044 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.446 | mm | 0.0498 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 11.98 | mm | 0.0479 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 13.092 | mm | 0.0524 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants.
