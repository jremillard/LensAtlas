# Camera lens, 6 elements, 50.03 mm, f/1.85

- lens: US11835692B2/example-2
- source: US11835692B2
- example: Example 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.03
- f_number: 1.85
- half_field_deg: 23.38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 6 elements and 2 aspheric surfaces. The focal length is 50.03 mm at f/1.85,
with a half field of 23.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 6 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.38 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.907 | 4.7 | 1.90525 / 35 | element 1 |
| 2 | 69.548 | 0.2 | air |  |
| 3 | 17.472 | 6.7 | 1.6968 / 55.5 | element 2 |
| 4 | 76.318 | 1 | 1.80518 / 25.4 | element 3 |
| 5 | 11.232 | 5.07 | air |  |
| 6 | infinity | 6.83 | air | stop |
| 7 | -20.163 | 1 | 1.6727 / 32.1 | element 4 |
| 8 | -40.59 | 1.2 | air |  |
| 9 | -25.73 | 3 | 1.5311 / 55.9 | element 5, asphere |
| 10 | -23.3 | 0.5 | air | asphere |
| 11 | 657.387 | 5.8 | 1.7725 / 49.6 | element 6 |
| 12 | -27.082 | 24.520922 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | -4.67639E-05 | -1.12292E-06 | 2.49541E-08 | -3.78123E-10 | 2.13795E-12 |
| 10 | 0 | -2.36398E-05 | -6.45466E-07 | 9.49554E-09 | -9.59556E-11 | 3.62348E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.03 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 24.52 | mm | 0.0981 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
