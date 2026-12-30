# Camera lens, 10 elements, 100 mm, f/1.2

- lens: US4852984A/example-7
- source: US4852984A
- example: Example 7, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.2
- half_field_deg: 14.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Telephoto lens of large aperture ratio". It
has 10 elements and one aspheric surface. The focal length is 100 mm at f/1.2, with a half field of
14.8 degrees.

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
- Half field: 14.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 156.22 | 8.96 | 1.60311 / 60.7 | element 1 |
| 2 | -554 | 0.18 | air |  |
| 3 | 94.7 | 7.8 | 1.6968 / 55.5 | element 2, asphere |
| 4 | 265.53 | 0.18 | air |  |
| 5 | 72.35 | 17.46 | 1.713 / 53.8 | element 3 |
| 6 | -944.2 | 2.44 | 1.74077 / 27.8 | element 4 |
| 7 | 59.1 | 11.31 | air |  |
| 8 | -196.91 | 4.88 | 1.80518 / 25.4 | element 5 |
| 9 | -77.13 | 2.44 | 1.618 / 63.4 | element 6 |
| 10 | 52.83 | 28.64 | air |  |
| 11 | -39.76 | 2.44 | 1.7552 / 27.5 | element 7 |
| 12 | 163.65 | 10.98 | 1.7725 / 49.6 | element 8 |
| 13 | -46.37 | 0.18 | air |  |
| 14 | 244.3 | 5.13 | 1.883 / 40.8 | element 9 |
| 15 | -351.24 | 0.18 | air |  |
| 16 | 76.64 | 7.29 | 1.713 / 53.8 | element 10 |
| 17 | 982.28 | 48.256515 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -2.82629E-08 | -7.951E-12 | -3.01197E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
