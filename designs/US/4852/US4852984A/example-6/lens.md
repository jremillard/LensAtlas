# Camera lens, 10 elements, 100 mm, f/1.4

- lens: US4852984A/example-6
- source: US4852984A
- example: Example 6, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Telephoto lens of large aperture ratio". It
has 10 elements and one aspheric surface. The focal length is 100 mm at f/1.4, with a half field of
12.2 degrees.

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
- Half field: 12.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 162.59 | 8.5 | 1.618 / 63.4 | element 1 |
| 2 | -673.59 | 0.15 | air |  |
| 3 | 86.84 | 6.5 | 1.713 / 53.8 | element 2 |
| 4 | 275.25 | 0.15 | air |  |
| 5 | 51.19 | 14.6 | 1.7725 / 49.6 | element 3, asphere |
| 6 | 500.02 | 2.2 | 1.76182 / 26.6 | element 4 |
| 7 | 40.97 | 10.21 | air |  |
| 8 | -164.82 | 4.5 | 1.84666 / 23.9 | element 5 |
| 9 | -66.29 | 2 | 1.57957 / 53.7 | element 6 |
| 10 | 44.82 | 22.23 | air |  |
| 11 | -45.08 | 2.2 | 1.80518 / 25.4 | element 7 |
| 12 | -673.6 | 9 | 1.83481 / 42.7 | element 8 |
| 13 | -59.23 | 0.15 | air |  |
| 14 | -379.94 | 5.1 | 1.7725 / 49.6 | element 9 |
| 15 | -74.49 | 0.15 | air |  |
| 16 | 58.79 | 5 | 1.618 / 63.4 | element 10 |
| 17 | 189.33 | 46.000501 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -4.23969E-08 | 7.11165E-12 | -6.07905E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The term A6 is printed with the letter B, the letter of A4, a second time. It stands in the place
  of C.
