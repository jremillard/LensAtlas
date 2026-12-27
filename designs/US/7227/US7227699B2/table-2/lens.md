# Camera lens, 16 elements, 4 mm, f/1.66

- lens: US7227699B2/table-2
- source: US7227699B2
- example: Table 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 1.66
- half_field_deg: 29.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pick-up
apparatus including same". It has 16 elements and one aspheric surface. The focal length is 4 mm at
f/1.66, with a half field of 29.5 degrees.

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
- Half field: 29.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 218.665 | 2.1 | 1.8061 / 33.3 | element 1 |
| 2 | 51.75 | 7.19 | 1.496999 / 81.5 | element 2 |
| 3 | -238.257 | 0.2 | air |  |
| 4 | 49.649 | 5.36 | 1.48749 / 70.2 | element 3 |
| 5 | 1735.093 | 0.2 | air |  |
| 6 | 39.329 | 3.68 | 1.603112 / 60.6 | element 4 |
| 7 | 82.119 | 0.9 | air |  |
| 8 | 53.938 | 0.85 | 1.834 / 37.2 | element 5 |
| 9 | 7.604 | 4 | air |  |
| 10 | -33.829 | 0.75 | 1.834 / 37.2 | element 6 |
| 11 | 28.446 | 0.38 | air |  |
| 12 | 15.201 | 4.11 | 1.84666 / 23.9 | element 7 |
| 13 | -17.513 | 0.7 | 1.834 / 37.2 | element 8 |
| 14 | 59.344 | 41.2 | air |  |
| 15 | infinity | 7.2 | air | stop |
| 16 | -87.147 | 0.65 | 1.882997 / 40.8 | element 9 |
| 17 | 14.785 | 2.78 | 1.761821 / 26.5 | element 10 |
| 18 | -662366.462 | 0.5 | air |  |
| 19 | 13.005 | 3.7 | 1.583126 / 59.4 | element 11, asphere |
| 20 | 75.297 | 0.8 | 1.698947 / 30.1 | element 12 |
| 21 | 16.037 | 1.62 | air |  |
| 22 | 82.352 | 2.01 | 1.712995 / 53.9 | element 13 |
| 23 | -36.622 | 8.94 | air |  |
| 24 | 27.666 | 2.22 | 1.603112 / 60.6 | element 14 |
| 25 | -100.169 | 0.2 | air |  |
| 26 | 22.681 | 0.8 | 1.84666 / 23.9 | element 15 |
| 27 | 12.326 | 3.59 | 1.48749 / 70.2 | element 16 |
| 28 | -65.795 | 3.07 | air |  |
| 29 | infinity | 0.43 | 1.5168 / 64.2 |  |
| 30 | infinity | 2.05 | 1.55232 / 63.4 |  |
| 31 | infinity | 0.83 | air |  |
| 32 | infinity | 17.5 | 1.51633 / 64.1 |  |
| 33 | infinity | 0.5 | 1.55671 / 58.6 |  |
| 34 | infinity | 1.493421 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 19 | -1.00377 | 9.32334E-06 | 9.77943E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
