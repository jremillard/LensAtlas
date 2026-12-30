# Camera lens, 7 elements, 18.3 mm, f/2.8

- lens: US9134507B2/example-8
- source: US9134507B2
- example: Example 8, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.3
- f_number: 2.8
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens, camera, and portable information
terminal device". It has 7 elements and 2 aspheric surfaces. The focal length is 18.3 mm at f/2.8,
with a half field of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50 | 0.8 | 1.51633 / 64.06 | element 1 |
| 2 | 11.239 | 2.03 | air | asphere |
| 3 | -17.41 | 0.6 | 1.6727 / 32.17 | element 2 |
| 4 | infinity | 0.2 | air |  |
| 5 | 12.482 | 2.3 | 1.7725 / 49.62 | element 3 |
| 6 | -33.848 | 1.51 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 13.642 | 2.82 | 1.883 / 40.8 | element 4 |
| 9 | -8.732 | 0.6 | 1.69895 / 30.05 | element 5 |
| 10 | 16.067 | 1.85 | air |  |
| 11 | -8.748 | 0.8 | 1.64769 / 33.84 | element 6 |
| 12 | -37.243 | 1.2 | 1.8208 / 42.71 | element 7 |
| 13 | -13.097 | 12.72 | air | asphere |
| 14 | infinity | 1.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.500144 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 2.31354 | 4.3906E-05 | -1.54647E-06 | 9.94796E-08 | -1.38635E-09 |
| 13 | -2.16285 | 2.75665E-04 | 4.58115E-06 | 1.02845E-07 | -1.35694E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.3 | mm | 0.0732 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
