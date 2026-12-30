# Zoom lens, 5 elements, 39.18 mm, f/4

- lens: US5434711A/example-9
- source: US5434711A
- example: Example 9, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39.18
- f_number: 4
- half_field_deg: 29.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 5
elements and 4 aspheric surfaces. The focal length is 39.18 mm at f/4, with a half field of 29.6
degrees.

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
- Half field: 29.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.291 | 1.5 | 1.80518 / 25.4 | element 1 |
| 2 | -92.81 | 0.2 | air |  |
| 3 | 18.554 | 4.15 | 1.51633 / 64.1 | element 2, asphere |
| 4 | 168.127 | 4.02 | air |  |
| 5 | -22.329 | 1.5 | 1.80518 / 25.4 | element 3, asphere |
| 6 | -33.438 | 5.5 | 1.62374 / 47.1 | element 4 |
| 7 | -12.452 | 18.93 | air | asphere |
| 8 | -14.559 | 1.5 | 1.72916 / 54.7 | element 5 |
| 9 | -85.136 | 9.342919 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -2.94363E-06 | -1.16804E-08 | 1.93023E-11 |
| 5 | 0 | -1.36991E-04 | -4.11833E-07 | -2.62701E-08 |
| 7 | 0 | -3.09498E-05 | -5.30566E-07 | 8.3814E-09 |
| 9 | 0 | -2.9431E-05 | 4.48673E-08 | -2.22366E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.18 | mm | 0.157 | printed | lens table of Example 9 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.34 | mm | 0.0374 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 7 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
