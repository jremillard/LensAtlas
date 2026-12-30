# Camera lens, 7 elements, 28 mm, f/2.88

- lens: US12360341B2/example-4
- source: US12360341B2
- example: Example 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28
- f_number: 2.88
- half_field_deg: 26.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens, camera, and portable information
terminal apparatus". It has 7 elements and 2 aspheric surfaces. The focal length is 28 mm at f/2.88,
with a half field of 26.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.447 | 2.95 | 1.854 / 40.38 | element 1, asphere |
| 2 | 30.602 | 0.7 | 1.74077 / 27.79 | element 2 |
| 3 | 7.393 | 2.11 | air |  |
| 4 | -18.01 | 0.7 | 1.60342 / 38.03 | element 3 |
| 5 | 56.812 | 0.1 | air |  |
| 6 | 18.661 | 2.01 | 1.83481 / 42.74 | element 4 |
| 7 | -35.218 | 1.22 | air |  |
| 8 | infinity | 1.2 | air | stop |
| 9 | 34.107 | 2.7 | 1.6516 / 58.55 | element 5 |
| 10 | -7.705 | 0.6 | 1.51823 / 58.9 | element 6 |
| 11 | 59.118 | 1.19 | air |  |
| 12 | -14.554 | 1 | 1.9027 / 31 | element 7 |
| 13 | -19.65 | 15.508 | air | asphere |
| 14 | infinity | 1.4 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.699924 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.52197E-05 | -7.06205E-07 | 1.01999E-08 | -2.76954E-10 |
| 13 | 0 | 9.97548E-05 | -2.74503E-07 | 4.0528E-08 | -4.4012E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28 | mm | 0.112 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
