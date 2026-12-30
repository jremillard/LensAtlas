# Camera lens, 10 elements, 3.8 mm, f/2.8

- lens: US7408583B2/example-7
- source: US7408583B2
- example: Example 7, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Camera, Inc. from the patent "Taking lens apparatus". It has 10
elements and 5 aspheric surfaces. The focal length is 3.8 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.097 | 0.9 | 1.85 / 40.04 | element 1 |
| 2 | 12.254 | 2.5 | air |  |
| 3 | infinity | 9.4 | 1.84666 / 23.82 |  |
| 4 | infinity | 1.302 | air |  |
| 5 | -38.002 | 1.4 | 1.522 / 52.2 | element 2, asphere |
| 6 | 6.643 | 1.8 | air | asphere |
| 7 | 10.201 | 2.009 | 1.67339 / 29.25 | element 3 |
| 8 | 203.867 | 17.613 | air |  |
| 9 | 43.33 | 1.782 | 1.6228 / 56.88 | element 4 |
| 10 | -10.11 | 1.5 | 1.84666 / 23.82 | element 5 |
| 11 | -17.478 | 0.5 | air |  |
| 12 | infinity | 0.73 | air | stop |
| 13 | 5.497 | 1.883 | 1.58144 / 40.89 | element 6 |
| 14 | 46.771 | 0.373 | air |  |
| 15 | 15.807 | 2.4 | 1.71736 / 29.42 | element 7 |
| 16 | -5.965 | 0.01 | 1.514 / 42.83 | element 8 |
| 17 | -5.965 | 1.2 | 1.84506 / 23.66 | element 9 |
| 18 | 4.85 | 2.224 | air | asphere |
| 19 | -4863.577 | 2.43 | 1.522 / 52.2 | element 10, asphere |
| 20 | -5.589 | 0.6 | air | asphere |
| 21 | infinity | 1.667 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.556 | air |  |
| 23 | infinity | 0.833 | 1.5168 / 64.2 |  |
| 24 | infinity | 1.189962 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 9.0321155E-04 | -3.2868934E-05 | 8.1046767E-07 | -9.5744135E-09 |
| 6 | 0 | 6.2734987E-04 | -4.0992204E-05 | 1.015382E-06 | -1.9962695E-08 |
| 18 | 0 | 1.420604E-03 | 1.0547883E-04 | 2.7427281E-06 | 0 |
| 19 | 0 | -8.9207427E-04 | 6.8444545E-06 | -5.2772806E-06 | 4.7336185E-08 |
| 20 | 0 | 1.0320751E-03 | -3.6561311E-05 | -1.0818467E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.051 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
