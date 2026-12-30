# Zoom lens, 16 elements, 20.6 mm, f/2.8

- lens: US5000550A/example-4
- source: US5000550A
- example: Example 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.6
- f_number: 2.8
- half_field_deg: 46.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide-angle type zoom lens having inner-focus
lens". It has 16 elements and one aspheric surface. The focal length is 20.6 mm at f/2.8, with a
half field of 46.5 degrees.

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
- Half field: 46.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62 | 2.2 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 19.897 | 10.3 | air |  |
| 3 | -432.725 | 3.5 | 1.61293 / 37 | element 2 |
| 4 | -77.22 | 3 | air |  |
| 5 | -49.998 | 1.6 | 1.883 / 40.8 | element 3 |
| 6 | 40.293 | 2.7 | 1.80518 / 25.4 | element 4 |
| 7 | 56.743 | 1 | air |  |
| 8 | 53.191 | 3.3 | 1.76182 / 26.5 | element 5 |
| 9 | -178.582 | 17.33 | air |  |
| 10 | 74.118 | 1.2 | 1.84666 / 23.9 | element 6 |
| 11 | 25.878 | 4.65 | 1.6516 / 58.5 | element 7 |
| 12 | -48.431 | 0.15 | air |  |
| 13 | 26.061 | 3.14 | 1.6516 / 58.5 | element 8 |
| 14 | 119.068 | 2.16 | air |  |
| 15 | infinity | 1.5 | air | stop |
| 16 | -61.291 | 1.1 | 1.816 / 46.6 | element 9 |
| 17 | 48.345 | 2.15 | air |  |
| 18 | -43.67 | 1.1 | 1.6968 / 55.5 | element 10 |
| 19 | 26.698 | 4.1 | 1.80518 / 25.4 | element 11 |
| 20 | -63.63 | 5.9 | air |  |
| 21 | 115.728 | 3 | 1.51633 / 64.1 | element 12 |
| 22 | -347.512 | 0.48 | air |  |
| 23 | 68.058 | 2 | 1.76182 / 26.5 | element 13 |
| 24 | 40.613 | 1.93 | air |  |
| 25 | 474.345 | 3.8 | 1.6968 / 55.5 | element 14 |
| 26 | -35.094 | 0.2 | air |  |
| 27 | 245.824 | 7.5 | 1.6516 / 58.5 | element 15 |
| 28 | -19.189 | 1.4 | 1.84666 / 23.9 | element 16 |
| 29 | -60.532 | 40.370838 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.21293E-06 | -3.58078E-10 | 1.24853E-13 | 4.24724E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.59999 | mm | 0.0824 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | -70.2 | mm | 0.281 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 40.3708). The
  patent means something else, or the number was misread.
- The space after surface 9, 14, 20 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
