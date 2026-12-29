# Zoom lens, 4 elements, 100 mm, f/3.5

- lens: US4596447A/example-1-1
- source: US4596447A
- example: Specific Example 1-1, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 28.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Conversion type varifocal lens system". It
has 4 elements and one aspheric surface. The focal length is 100 mm at f/3.5, with a half field of
28.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.98 | 9.79 | 1.7725 / 49.6 | element 1 |
| 2 | 90.1 | 4.12 | air |  |
| 3 | -148.21 | 2.54 | 1.80518 / 25.4 | element 2 |
| 4 | 48.14 | 8.16 | air |  |
| 5 | 87.26 | 7.69 | 1.70154 / 41.2 | element 3 |
| 6 | -66.72 | 0.51 | air |  |
| 7 | infinity | 14.23 | air | stop |
| 8 | -21.66 | 2.54 | 1.49171 / 57.4 | element 4, asphere |
| 9 | -33.53 | 52.458035 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0 | -1.8634E-05 | 3.0483E-06 | 3.9056E-07 | -3.2473E-08 | -1.0389E-09 | 2.0886E-10 | -7.6774E-12 |

| surface | A10 |
|---|---|
| 8 | 3.9298E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Specific Example 1-1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 52.392 | mm | 0.21 | printed | lens table of Specific Example 1-1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
