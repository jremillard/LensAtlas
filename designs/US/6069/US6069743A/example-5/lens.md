# Zoom lens, 9 elements, 5 mm, f/2.8

- lens: US6069743A/example-5
- source: US6069743A
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: 2.8
- half_field_deg: 32.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 5 mm at f/2.8, with a half field of 32.44 degrees.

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
- Half field: 32.44 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.461 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 28.944 | 5.7 | 1.7 / 48.08 | element 2 |
| 3 | -174.426 | 0.15 | air |  |
| 4 | 22.21669 | 0 | air | asphere |
| 5 | 22.21689 | 3.6 | 1.72916 / 54.68 | element 3 |
| 6 | 67.268 | 1 | air |  |
| 7 | 53.855 | 0.9 | 1.72916 / 54.68 | element 4 |
| 8 | 8.6 | 3.6 | air |  |
| 9 | -22.077 | 0.9 | 1.72916 / 54.68 | element 5 |
| 10 | 7.546 | 0.9 | air |  |
| 11 | 9.06 | 2.5 | 1.84666 / 23.78 | element 6 |
| 12 | 29.6 | 16.078 | air |  |
| 13 | infinity | 3.108 | air | stop |
| 14 | 11.075 | 2.5 | 1.48749 / 70.23 | element 7, asphere |
| 15 | -74.788 | 5.136 | air |  |
| 16 | 17.999 | 0.9 | 1.84666 / 23.78 | element 8 |
| 17 | 7.015 | 3.3 | 1.72916 / 54.68 | element 9 |
| 18 | -21.293 | 5.328 | air | asphere |
| 19 | infinity | 2 | 1.54771 / 62.84 |  |
| 20 | infinity | 1 | air |  |
| 21 | infinity | 1 | 1.51633 / 64.14 |  |
| 22 | infinity | 2.009706 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -2.35466E-10 | -4.935E-13 | -7.16209E-16 | 2.4381E-07 |
| 14 | 0 | -2.4491E-04 | 2.5908E-05 | -4.1631E-06 | 2.4381E-07 |
| 18 | 0 | 1.3331E-04 | 1.0955E-06 | -1.2837E-07 | 4.1802E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2 | mm | 0.051 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 12, 13, 15, 18 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
