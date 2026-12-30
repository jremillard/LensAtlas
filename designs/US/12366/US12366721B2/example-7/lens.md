# Camera lens, 7 elements, 23.42 mm, f/2.88

- lens: US12366721B2/example-7
- source: US12366721B2
- example: Example 7, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.42
- f_number: 2.88
- half_field_deg: 30.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens, camera, and mobile information
terminal apparatus". It has 7 elements and 2 aspheric surfaces. The focal length is 23.42 mm at
f/2.88, with a half field of 30.9 degrees.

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
- Half field: 30.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.393 | 2.12 | 1.8208 / 42.71 | element 1, asphere |
| 2 | 14.35 | 0.7 | 1.69895 / 30.05 | element 2 |
| 3 | 7.44 | 1.92 | air |  |
| 4 | -29.751 | 0.7 | 1.64769 / 33.84 | element 3 |
| 5 | 22.787 | 0.1 | air |  |
| 6 | 14.677 | 2.29 | 1.883 / 40.69 | element 4 |
| 7 | -191.434 | 1.2 | air |  |
| 8 | infinity | 1.2 | air | stop |
| 9 | 17.856 | 2.86 | 1.881 / 40.14 | element 5 |
| 10 | -8.223 | 0.6 | 1.6727 / 32.17 | element 6 |
| 11 | 21.102 | 1.3 | air |  |
| 12 | -18 | 1 | 1.88202 / 37.22 | element 7 |
| 13 | -22.111 | 13.94 | air | asphere |
| 14 | infinity | 1.4 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.700312 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.0871E-05 | -4.27926E-07 | -1.04734E-08 | -1.48266E-10 |
| 13 | 0 | 1.88752E-04 | 9.04904E-07 | 8.62046E-08 | -1.22399E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.42 | mm | 0.0937 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
