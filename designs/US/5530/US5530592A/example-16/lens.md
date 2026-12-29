# Zoom lens, 12 elements, 1 to 8 mm, f/1.65

- lens: US5530592A/example-16
- source: US5530592A
- example: Example 16, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 8
- f_number: 1.65
- half_field_deg: 29.05 to 3.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 12
elements and 2 aspheric surfaces. The focal length is 1 to 8 mm at f/1.65, with a half field of
29.05 to 3.95 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 29.05 | 0.19 | 3.7 | 3.55 | 0.74 | 0.378069 |
| 2 | 3.05 | 1.65 | not given | 2.26 | 1.41 | 2.62 | 1.89 | 0.382269 |
| 3 | 8 | 1.65 | 3.95 | 3.63 | 0.26 | 3.55 | 0.74 | 0.384813 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.019 | 0.277 | 1.80518 / 25.4 | element 1 |
| 2 | 4.876 | 1.259 | 1.60311 / 60.7 | element 2 |
| 3 | -39.08 | 0.037 | air |  |
| 4 | 4.79 | 0.703 | 1.6968 / 55.5 | element 3 |
| 5 | 15.516 | d5 | air |  |
| 6 | 12.553 | 0.166 | 1.883 / 40.8 | element 4 |
| 7 | 1.538 | 0.635 | air |  |
| 8 | -2.51 | 0.129 | 1.6968 / 55.5 | element 5 |
| 9 | 2.733 | 0.185 | air |  |
| 10 | 3.114 | 0.37 | 1.84666 / 23.8 | element 6 |
| 11 | -25.032 | d11 | air |  |
| 12 | 43.47 | 0.129 | 1.60311 / 60.7 | element 7 |
| 13 | 2.717 | 0.74 | air |  |
| 14 | infinity | 0.277 | air | stop |
| 15 | 5.891 | 0.648 | 1.60342 / 38 | element 8, asphere |
| 16 | -5.939 | d16 | air |  |
| 17 | 10.288 | 0.629 | 1.51633 / 64.2 | element 9 |
| 18 | -6.932 | 0.027 | air |  |
| 19 | 7.417 | 0.166 | 1.80518 / 25.4 | element 10 |
| 20 | 2.617 | 1.111 | 1.48749 / 70.2 | element 11 |
| 21 | -6.833 | d21 | air |  |
| 22 | 3.163 | 0.37 | 1.58313 / 59.4 | element 12, asphere |
| 23 | 4.993 | 0.74 | air |  |
| 24 | infinity | 0.463 | 1.51633 / 64.2 |  |
| 25 | infinity | 3.703 | 1.60342 / 38 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.253 | -1.968E-04 | 1.898E-04 | 1.111E-04 | -9.399E-05 |
| 22 | 0.1392 | -3.106E-05 | -3.892E-04 | 1.106E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 16 in text.md |
| f_2 | focal length | position 2 | 3.05 | mm | 0.0122 | printed | lens table of Example 16 in text.md |
| f_3 | focal length | position 3 | 8 | mm | 0.051 | printed | lens table of Example 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
