# Camera lens, 6 elements, 6.43 mm, f/3.1

- lens: US7952813B2/table-3
- source: US7952813B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.43
- f_number: 3.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging apparatus
that uses the same". It has 6 elements and 6 aspheric surfaces. The focal length is 6.43 mm at
f/3.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.09 | 0.71 | 1.7725 / 49.6 | element 1 |
| 2 | 5.7 | 1.5 | air |  |
| 3 | 8.681 | 1.6 | 1.60641 / 27.2 | element 2, asphere |
| 4 | 20.781 | 12.49 | air | asphere |
| 5 | 4.702 | 1.66 | 1.883 / 40.8 | element 3 |
| 6 | -10.135 | 0.5 | 1.76182 / 26.5 | element 4 |
| 7 | 13.493 | 0.33 | air |  |
| 8 | 8.924 | 0.7 | 1.632 / 23 | element 5, asphere |
| 9 | 3.757 | 4.52 | air | asphere |
| 10 | 24.361 | 2.02 | 1.54358 / 55.7 | element 6, asphere |
| 11 | -14.349 | 2.5 | air | asphere |
| 12 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.51 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.603178 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.1231E-04 | -6.2884E-06 | -9.3388E-07 | 6.6233E-08 |
| 4 | 0 | -1.7472E-04 | -3.2203E-05 | 7.4467E-07 | 2.2567E-08 |
| 8 | 0 | -9.7557E-04 | 4.3457E-05 | -1.461E-04 | 2.2044E-05 |
| 9 | 0 | 2.7062E-03 | 4.2798E-04 | -1.9849E-04 | 3.6073E-05 |
| 10 | 0 | -4.1052E-05 | -3.336E-06 | 4.1743E-06 | -1.2454E-07 |
| 11 | 0 | 7.3675E-04 | -1.472E-04 | 1.1081E-05 | -2.6831E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.43 | mm | 0.0257 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.59 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.603178). The patent means something else, or the number was misread.
