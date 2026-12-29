# Projection lens, 9 elements, 25.02 mm, f/2.2

- lens: US5969875A/example-1
- source: US5969875A
- example: Example 1, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.02
- f_number: 2.2
- half_field_deg: 27.9
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Projecting optical system". It has 9
elements and one aspheric surface. The focal length is 25.02 mm at f/2.2, with a half field of 27.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.11 | 11.9 | 1.51633 / 64.2 | element 1 |
| 2 | -267.29 | 0.2 | air |  |
| 3 | 41.99 | 3 | 1.49171 / 57.4 | element 2, asphere |
| 4 | 23.96 | 15.97 | air |  |
| 5 | -45.36 | 2 | 1.6968 / 55.5 | element 3 |
| 6 | 77.27 | 15.5 | air |  |
| 7 | 719.44 | 2 | 1.6968 / 55.5 | element 4 |
| 8 | 35.11 | 10.63 | air |  |
| 9 | 60.86 | 6.7 | 1.84666 / 23.8 | element 5 |
| 10 | -1926.28 | 41 | air |  |
| 11 | -1394.67 | 2.6 | 1.84666 / 28.8 | element 6 |
| 12 | 49.85 | 15.5 | 1.62299 / 58.2 | element 7 |
| 13 | -55.38 | 0.2 | air |  |
| 14 | 64.7 | 7 | 1.60311 / 60.7 | element 8 |
| 15 | -708.4 | 25 | air |  |
| 16 | infinity | 59 | air | stop |
| 17 | 32.36 | 6.5 | 1.51633 / 64.2 | element 9, conic |
| 18 | infinity | 6.080618 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0.1143 | 1.214E-07 | 2.197E-09 | -6.275E-12 | 8.438E-15 | -9E-18 | 4.502E-21 |
| 17 | -2.304 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.02 | mm | 0.1 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
