# Zoom lens, 10 elements, 5 to 50 mm, f/2.8 to 3.94

- lens: US6069743A/example-4
- source: US6069743A
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 50
- f_number: 2.8 to 3.94
- half_field_deg: 32.62 to 3.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements and
3 aspheric surfaces. The focal length is 5 to 50 mm at f/2.8 to 3.94, with a half field of 32.62 to
3.44 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d13 | d17 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 2.8 | 32.615 | 1 | 24.141 | 7.886 | 3.006 | 3.287 | 1.996942 |
| 2 | 15.82 | 3.24 | 10.665 | 15.236 | 9.905 | 5.198 | 3.15 | 5.82 | 1.985116 |
| 3 | 50 | 3.94 | 3.445 | 24.141 | 1 | 1 | 7.317 | 5.852 | 2.006871 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.42 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 42.104 | 5.7 | 1.48749 / 70.23 | element 2 |
| 3 | -102.355 | 0.15 | air |  |
| 4 | 27.966 | 3.6 | 1.72916 / 54.68 | element 3 |
| 5 | 71.43612 | 0 | 1001 / -3.45 | diffractive layer |
| 6 | 71.43781 | d6 | air | asphere |
| 7 | 63.499 | 0.9 | 1.83481 / 42.72 | element 4 |
| 8 | 8.6 | 4 | air |  |
| 9 | -19.067 | 0.9 | 1.51742 / 52.43 | element 5 |
| 10 | 8.997 | 0.6 | air |  |
| 11 | 10.458 | 2.5 | 1.84666 / 23.78 | element 6 |
| 12 | 46.41 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 7.061 | 3.3 | 1.51633 / 64.14 | element 7, asphere |
| 15 | -51.879 | 0.15 | air |  |
| 16 | 11.101 | 0.9 | 1.69895 / 30.13 | element 8 |
| 17 | 6.07 | d17 | air |  |
| 18 | 8.277 | 0.9 | 1.84666 / 23.78 | element 9 |
| 19 | 5.947 | 5.7 | 1.48749 / 70.23 | element 10 |
| 20 | 1101.229 | d20 | air | asphere |
| 21 | infinity | 2 | 1.54771 / 62.84 |  |
| 22 | infinity | 1 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.14 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 2.19617E-10 | 3.64896E-13 | -8.6969E-16 |
| 14 | 0 | -2.8489E-04 | -2.6376E-06 | -7.497E-08 |
| 20 | 0 | 2.1409E-04 | 8.4026E-07 | -1.2058E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 15.82 | mm | 0.0633 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.99 | mm | 0.00796 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.01 | mm | 0.00804 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent describes the diffractive surface as a thin layer with the index 1001 and the Abbe
  number -3.45, whose two faces have nearly the same radius. The layer is in the table as printed.
