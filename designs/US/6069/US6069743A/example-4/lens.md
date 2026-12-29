# Zoom lens, 10 elements, 5 mm, f/2.8

- lens: US6069743A/example-4
- source: US6069743A
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: 2.8
- half_field_deg: 32.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements and
3 aspheric surfaces. The focal length is 5 mm at f/2.8, with a half field of 32.62 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.615 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.42 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 42.104 | 5.7 | 1.48749 / 70.23 | element 2 |
| 3 | -102.355 | 0.15 | air |  |
| 4 | 27.966 | 3.6 | 1.72916 / 54.68 | element 3 |
| 5 | 71.43612 | 0 | air |  |
| 6 | 71.43781 | 1 | air | asphere |
| 7 | 63.499 | 0.9 | 1.83481 / 42.72 | element 4 |
| 8 | 8.6 | 4 | air |  |
| 9 | -19.067 | 0.9 | 1.51742 / 52.43 | element 5 |
| 10 | 8.997 | 0.6 | air |  |
| 11 | 10.458 | 2.5 | 1.84666 / 23.78 | element 6 |
| 12 | 46.41 | 24.141 | air |  |
| 13 | infinity | 7.886 | air | stop |
| 14 | 7.061 | 3.3 | 1.51633 / 64.14 | element 7, asphere |
| 15 | -51.879 | 0.15 | air |  |
| 16 | 11.101 | 0.9 | 1.69895 / 30.13 | element 8 |
| 17 | 6.07 | 3.006 | air |  |
| 18 | 8.277 | 0.9 | 1.84666 / 23.78 | element 9 |
| 19 | 5.947 | 5.7 | 1.48749 / 70.23 | element 10 |
| 20 | 1101.229 | 3.287 | air | asphere |
| 21 | infinity | 2 | 1.54771 / 62.84 |  |
| 22 | infinity | 1 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.14 |  |
| 24 | infinity | 2.003862 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 2.19617E-10 | 3.64896E-13 | -8.6969E-16 |
| 14 | 0 | -2.8489E-04 | -2.6376E-06 | -7.497E-08 |
| 20 | 0 | 2.1409E-04 | 8.4026E-07 | -1.2058E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 12, 13, 17, 20 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
