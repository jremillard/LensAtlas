# Camera lens, 4 elements, 2.932 mm, f/2.8

- lens: US7841785B2/example-16
- source: US7841785B2
- example: Example 16, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.932
- f_number: 2.8
- half_field_deg: 29.47
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device, portable
terminal, and method for manufacturing imaging lens". It has 4 elements and 4 aspheric surfaces. The
focal length is 2.932 mm at f/2.8, with a half field of 29.47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.47 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.132 | 0.2 | 1.58 / 45.5 | element 1, asphere |
| 2 | infinity | 0.273 | 1.474 / 65.4 |  |
| 3 | infinity | 0.461 | 1.474 / 65.4 | stop |
| 4 | infinity | 0.02 | 1.47 / 54.8 | element 2 |
| 5 | 1.306 | 0.835 | air | asphere |
| 6 | 3.298 | 0.2 | 1.58 / 45.5 | element 3, asphere |
| 7 | infinity | 0.5 | 1.474 / 65.4 |  |
| 8 | infinity | 0.18 | 1.58 / 45.5 | element 4 |
| 9 | 18.311 | 0.719 | air | asphere |
| 10 | infinity | -0.000068 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.169 | -3.94E-02 | 5.09E-02 | -9.03E-02 |
| 5 | -1.06 | 2.27E-01 | 2.19E-01 | -4.14E-01 |
| 6 | 0.625 | -1.05E-02 | -3.11E-02 | 9.96E-03 |
| 9 | -4100 | 8.02E-02 | -6.36E-02 | 6.91E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.932 | mm | 0.0117 | printed | lens table of Example 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
