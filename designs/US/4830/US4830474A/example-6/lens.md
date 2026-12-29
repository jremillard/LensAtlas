# Camera lens, 6 elements, 35.35 mm, f/4

- lens: US4830474A/example-6
- source: US4830474A
- example: Example 6, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.35
- f_number: 4
- half_field_deg: 31.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system". It
has 6 elements and one aspheric surface. The focal length is 35.35 mm at f/4, with a half field of
31.45 degrees.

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
- Half field: 31.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.78 | 2.82 | 1.804 / 46.6 | element 1 |
| 2 | -146.33 | 0.64 | air |  |
| 3 | -35.68 | 1.56 | 1.62588 / 35.7 | element 2 |
| 4 | 22.68 | 2.08 | air |  |
| 5 | -27 | 2.41 | 1.7725 / 49.6 | element 3 |
| 6 | -18.86 | 1.77 | air |  |
| 7 | infinity | 3.19 | air | stop |
| 8 | 24.62 | 2.23 | 1.834 / 37.2 | element 4 |
| 9 | -51.93 | 1.1 | air |  |
| 10 | -24.35 | 1.46 | 1.72825 / 28.5 | element 5 |
| 11 | 30.29 | 2.01 | air |  |
| 12 | -18.02 | 3.01 | 1.7725 / 49.6 | element 6 |
| 13 | -12.85 | 25.805364 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 13 | 0 | -6.259E-05 | 2.309E-05 | -2.831E-07 | 8.669E-09 | -5.575E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.35 | mm | 0.141 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
