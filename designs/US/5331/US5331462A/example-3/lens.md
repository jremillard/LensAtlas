# Projection lens, 7 elements, 86.7 mm, f/3.6

- lens: US5331462A/example-3
- source: US5331462A
- example: Example 3, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 86.7
- f_number: 3.6
- half_field_deg: 27.4
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens having a long back focal length".
It has 7 elements and 2 aspheric surfaces. The focal length is 86.7 mm at f/3.6, with a half field
of 27.4 degrees.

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
- Half field: 27.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.765 | 3 | 1.6968 / 55.5 | element 1 |
| 2 | 31.683 | 4.62 | air |  |
| 3 | 40.253 | 3.5 | 1.491 / 57 | element 2, asphere |
| 4 | 36.112 | 54.67 | air | asphere |
| 5 | 93.349 | 2.5 | 1.7725 / 49.6 | element 3 |
| 6 | 42.261 | 8.36 | 1.69895 / 30.1 | element 4 |
| 7 | 291.608 | 39.11 | air |  |
| 8 | -185.799 | 3 | 1.84666 / 23.9 | element 5 |
| 9 | 123.129 | 12.91 | 1.51633 / 64.2 | element 6 |
| 10 | -66.397 | 0.2 | air |  |
| 11 | 463.509 | 5.59 | 1.6968 / 55.5 | element 7 |
| 12 | -130.11 | 182.554314 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.6256E-06 | 6.415E-10 | 9.2803E-13 | 1.7493E-15 |
| 4 | 0 | -3.9349E-07 | -1.0668E-09 | 1.2718E-12 | -1.2618E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.7 | mm | 0.347 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
