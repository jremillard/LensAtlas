# Projection lens, 7 elements, 86.1 mm, f/3.6

- lens: US5331462A/example-1
- source: US5331462A
- example: Example 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 86.1
- f_number: 3.6
- half_field_deg: 27.1
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens having a long back focal length".
It has 7 elements and one aspheric surface. The focal length is 86.1 mm at f/3.6, with a half field
of 27.1 degrees.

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
- Half field: 27.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.78 | 3 | 1.6968 / 55.5 | element 1 |
| 2 | 27.83 | 4.62 | air |  |
| 3 | 37.45 | 3.5 | 1.491 / 57 | element 2, asphere |
| 4 | 37.42 | 49.28 | air |  |
| 5 | 93.21 | 2.5 | 1.7725 / 49.6 | element 3 |
| 6 | 42.14 | 7.44 | 1.69895 / 30.1 | element 4 |
| 7 | 245.08 | 42.17 | air |  |
| 8 | -188.77 | 3 | 1.84666 / 23.9 | element 5 |
| 9 | 136.81 | 10.2 | 1.51633 / 64.2 | element 6 |
| 10 | -64.42 | 0.2 | air |  |
| 11 | 492.26 | 6.18 | 1.6968 / 55.5 | element 7 |
| 12 | -124.36 | 181.300323 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.727E-06 | 3.461E-09 | -3.478E-12 | 1.199E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.1 | mm | 0.344 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a back focal length SK of 187.24 mm. The calculated one is 181.30 mm for an
  object at infinity; 187.24 mm would be the image distance for a screen about 1.3 m away. The text
  prints no screen distance.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
