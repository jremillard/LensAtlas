# Camera lens, 11 elements, 33.75 mm, f/1.72

- lens: US11609410B2/embodiment-2
- source: US11609410B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.75
- f_number: 1.72
- half_field_deg: 32.66
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system, optical apparatus, and
image pickup apparatus". It has 11 elements and one aspheric surface. The focal length is 33.75 mm
at f/1.72, with a half field of 32.66 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.66 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.427 | 2.48 | 1.58313 / 59.4 | element 1 |
| 2 | 33.109 | 11.02 | air |  |
| 3 | -280.87 | 1.98 | 1.58313 / 59.4 | element 2 |
| 4 | 53.587 | 10.14 | air |  |
| 5 | 67.837 | 6 | 1.72916 / 54.7 | element 3 |
| 6 | -223.991 | 0.99 | air |  |
| 7 | 60.882 | 4.04 | 1.713 / 53.9 | element 4 |
| 8 | 1617.573 | 0.2 | air |  |
| 9 | 69.321 | 2.5 | 1.51633 / 64.1 | element 5 |
| 10 | 37.128 | 11.29 | air |  |
| 11 | 41.884 | 7.14 | 1.83481 / 42.7 | element 6 |
| 12 | -52.238 | 1.5 | 1.6398 / 34.5 | element 7 |
| 13 | 38.909 | 10.94 | air |  |
| 14 | infinity | 7.02 | air | stop |
| 15 | -18.564 | 1.6 | 1.80518 / 25.4 | element 8 |
| 16 | 664.345 | 3.79 | 1.83481 / 42.7 | element 9 |
| 17 | -47.124 | 0.46 | air | asphere |
| 18 | -450.032 | 6.07 | 1.7725 / 49.6 | element 10 |
| 19 | -26.878 | 0.44 | air |  |
| 20 | -49.113 | 4.18 | 1.7725 / 49.6 | element 11 |
| 21 | -31.938 | 39.13794 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 3.09216 | 1.76602E-05 | 8.65801E-09 | 1.34333E-11 | -5.69195E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.75 | mm | 0.135 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39.14 | mm | 0.157 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 10, 13 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
