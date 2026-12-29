# Zoom lens, 12 elements, 1 to 8 mm, f/1.65

- lens: US5530592A/example-1
- source: US5530592A
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 8
- f_number: 1.65
- half_field_deg: 28.2 to 3.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 12
elements and one aspheric surface. The focal length is 1 to 8 mm at f/1.65, with a half field of
28.2 to 3.65 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.2 | 0.17 | 5.29 | 2.25 | 0.238422 |
| 2 | 2.8 | 1.65 | not given | 3.19 | 2.27 | 1.93 | 0.557798 |
| 3 | 8 | 1.65 | 3.65 | 5.2 | 0.25 | 2.25 | 0.244182 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.76 | 0.305 | 1.80518 / 25.4 | element 1 |
| 2 | 5.255 | 0.915 | 1.60311 / 60.7 | element 2 |
| 3 | 57.424 | 0.033 | air |  |
| 4 | 5.401 | 0.559 | 1.6968 / 55.5 | element 3 |
| 5 | 14.08 | d5 | air |  |
| 6 | 6.644 | 0.152 | 1.883 / 40.8 | element 4 |
| 7 | 1.421 | 0.593 | air |  |
| 8 | -7.409 | 0.135 | 1.6968 / 55.5 | element 5 |
| 9 | 3.188 | 0.169 | air |  |
| 10 | 2.673 | 0.423 | 1.84666 / 23.8 | element 6 |
| 11 | 19.594 | d11 | air |  |
| 12 | infinity | 0.254 | air | stop |
| 13 | 16.349 | 0.152 | 1.804 / 46.6 | element 7 |
| 14 | 1.863 | 0.644 | 1.60342 / 38 | element 8 |
| 15 | -5.937 | d15 | air | asphere |
| 16 | -90.322 | 0.423 | 1.48749 / 70.2 | element 9 |
| 17 | -4.286 | 0.025 | air |  |
| 18 | 8.585 | 0.169 | 1.80518 / 25.4 | element 10 |
| 19 | 2.706 | 0.576 | 1.48749 / 70.2 | element 11 |
| 20 | -19.124 | 0.025 | air |  |
| 21 | 3.892 | 0.542 | 1.48749 / 70.2 | element 12 |
| 22 | -5.134 | 0.678 | air |  |
| 23 | infinity | 0.423 | 1.51633 / 64.2 |  |
| 24 | infinity | 3.389 | 1.60342 / 38 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.4801 | 1.002E-03 | -9.996E-04 | -1.09E-04 | 1.947E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 2.8 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 8 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
