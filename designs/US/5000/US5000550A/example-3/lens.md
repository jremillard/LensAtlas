# Zoom lens, 15 elements, 20.6 to 34.27 mm, f/2.8

- lens: US5000550A/example-3
- source: US5000550A
- example: Example 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.6 to 34.27
- f_number: 2.8
- half_field_deg: 46.5 to 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide-angle type zoom lens having inner-focus
lens". It has 15 elements and one aspheric surface. The focal length is 20.6 to 34.27 mm at f/2.8,
with a half field of 46.5 to 32.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d18 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 20.6 | 2.8 | 46.5 | 19.1 | 2.15 | 5.9 | 39.703739 |
| 2 | 27.4 | 2.8 | not given | 8.59 | 4.63 | 3.42 | 44.897886 |
| 3 | 34.27 | 2.8 | 32.5 | 2.57 | 7.11 | 0.94 | 50.08308 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62 | 2.2 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 19.719 | 11 | air |  |
| 3 | -160.795 | 3 | 1.61293 / 37 | element 2 |
| 4 | -91.758 | 3.6 | air |  |
| 5 | -51.064 | 1.6 | 1.883 / 40.8 | element 3 |
| 6 | 85.28 | 3.5 | 1.84666 / 23.9 | element 4 |
| 7 | -114.765 | d7 | air |  |
| 8 | 84.439 | 1.2 | 1.84666 / 23.9 | element 5 |
| 9 | 27.478 | 4.65 | 1.6516 / 58.5 | element 6 |
| 10 | -51.499 | 0.15 | air |  |
| 11 | 24.468 | 3.14 | 1.6516 / 58.5 | element 7 |
| 12 | 119.825 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | -68.773 | 1.1 | 1.816 / 46.6 | element 8 |
| 15 | 45.327 | 2.15 | air |  |
| 16 | -43.961 | 1.1 | 1.6968 / 55.5 | element 9 |
| 17 | 23.936 | 4.1 | 1.80518 / 25.4 | element 10 |
| 18 | -67.829 | d18 | air |  |
| 19 | 94.338 | 3 | 1.51633 / 64.1 | element 11 |
| 20 | -166.021 | 0.13 | air |  |
| 21 | 63.134 | 2 | 1.76182 / 26.5 | element 12 |
| 22 | 38.688 | 1.93 | air |  |
| 23 | 1111.903 | 3.8 | 1.6968 / 55.5 | element 13 |
| 24 | -38.361 | 0.2 | air |  |
| 25 | 248.146 | 7.5 | 1.6516 / 58.5 | element 14 |
| 26 | -17.633 | 1.4 | 1.84666 / 23.9 | element 15 |
| 27 | -55.85 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.36045E-06 | -2.58667E-10 | 2.8602E-13 | 4.22784E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 27.4 | mm | 0.11 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 34.27 | mm | 0.137 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
