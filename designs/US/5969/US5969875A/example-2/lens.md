# Projection lens, 9 elements, 25.68 mm, f/2.2

- lens: US5969875A/example-2
- source: US5969875A
- example: Example 2, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.68
- f_number: 2.2
- half_field_deg: 27.3
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Projecting optical system". It has 9
elements and one aspheric surface. The focal length is 25.68 mm at f/2.2, with a half field of 27.3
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
- Half field: 27.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.07 | 13.45 | 1.51633 / 64.2 | element 1 |
| 2 | -276.19 | 0.2 | air |  |
| 3 | 40.68 | 2.5 | 1.51633 / 64.2 | element 2, asphere |
| 4 | 24.91 | 15.54 | air |  |
| 5 | -44.69 | 2 | 1.60311 / 60.7 | element 3 |
| 6 | 39.17 | 24.07 | air |  |
| 7 | 2312.97 | 2 | 1.72 / 50.3 | element 4 |
| 8 | 42.57 | 6.41 | air |  |
| 9 | 58.23 | 7.21 | 1.84666 / 23.8 | element 5 |
| 10 | -1483.94 | 33.2 | air |  |
| 11 | -563.75 | 2.2 | 1.84666 / 23.8 | element 6 |
| 12 | 51.81 | 15.57 | 1.60311 / 60.7 | element 7 |
| 13 | -52.61 | 0.2 | air |  |
| 14 | 67.19 | 8.05 | 1.60311 / 60.7 | element 8 |
| 15 | -260.05 | 25 | air |  |
| 16 | infinity | 59 | air | stop |
| 17 | 30.46 | 6.5 | 1.51633 / 64.2 | element 9, conic |
| 18 | infinity | 5.842377 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.07184 | -4.873E-08 | 2.024E-09 | -4.224E-12 | 1.956E-15 | 6.161E-19 | -2.087E-21 |
| 17 | -2.304 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.68 | mm | 0.103 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- r6 is printed as "39/17" and read as 39.17.
