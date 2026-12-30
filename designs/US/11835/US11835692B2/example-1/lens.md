# Camera lens, 6 elements, 49.57 mm, f/1.85

- lens: US11835692B2/example-1
- source: US11835692B2
- example: Example 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 49.57
- f_number: 1.85
- half_field_deg: 23.58
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 6 elements and 2 aspheric surfaces. The focal length is 49.57 mm at f/1.85,
with a half field of 23.58 degrees.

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
- Half field: 23.58 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.621 | 4.2 | 1.83481 / 42.7 | element 1 |
| 2 | 68.136 | 0.18 | air |  |
| 3 | 17.772 | 6.7 | 1.79952 / 42.2 | element 2 |
| 4 | 59.525 | 1.1 | 1.80518 / 25.4 | element 3 |
| 5 | 11.427 | 5.27 | air |  |
| 6 | infinity | 6.2 | air | stop |
| 7 | -16.726 | 0.9 | 1.6727 / 32.1 | element 4 |
| 8 | -29.829 | 0.83 | air |  |
| 9 | -25 | 2.95 | 1.5311 / 55.9 | element 5, asphere |
| 10 | -18.373 | 0.98 | air | asphere |
| 11 | 280.004 | 4.6 | 1.734 / 51.5 | element 6 |
| 12 | -34.002 | 25.667112 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | -4.12032E-05 | -2.90015E-07 | -4.67119E-09 | 7.90646E-11 | -9.2847E-13 |
| 10 | 0 | -2.41619E-05 | -3.29146E-07 | 1.91098E-10 | -9.28593E-13 | -2.29193E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.57 | mm | 0.198 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 25.67 | mm | 0.103 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
