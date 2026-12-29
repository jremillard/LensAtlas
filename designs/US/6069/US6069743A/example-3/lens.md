# Zoom lens, 9 elements, 5 to 49.99 mm, f/2.8 to 3.03

- lens: US6069743A/example-3
- source: US6069743A
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 49.99
- f_number: 2.8 to 3.03
- half_field_deg: 32.67 to 3.41
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 5 to 49.99 mm at f/2.8 to 3.03, with a half field of 32.67 to
3.41 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d13 | d15 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 2.8 | 32.675 | 1 | 20.256 | 3 | 6.719 | 6.095 | 1.996402 |
| 2 | 15.78 | 3.1 | 10.79 | 12.463 | 8.793 | 1.328 | 5.911 | 8.565 | 1.98975 |
| 3 | 49.99 | 3.03 | 3.41 | 20.256 | 1 | 1 | 9.358 | 5.446 | 2.010094 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.883 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 34.384 | 5.7 | 1.72916 / 54.68 | element 2 |
| 3 | -298.508 | 0.15 | air |  |
| 4 | 24.844 | 3.6 | 1.72916 / 54.68 | element 3 |
| 5 | 60.31897 | 0 | 1001 / -3.45 | diffractive layer |
| 6 | 60.32093 | d6 | air | asphere |
| 7 | 57.959 | 0.9 | 1.83481 / 42.72 | element 4 |
| 8 | 8.6 | 4 | air |  |
| 9 | -19.933 | 0.9 | 1.6516 / 58.55 | element 5 |
| 10 | 7.999 | 0.6 | air |  |
| 11 | 9.233 | 2.5 | 1.84666 / 23.78 | element 6 |
| 12 | 37.068 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 12.491 | 2.5 | 1.48749 / 70.23 | element 7, asphere |
| 15 | -620.74 | d15 | air |  |
| 16 | 12.6 | 0.9 | 1.84666 / 23.78 | element 8 |
| 17 | 6.623 | 4.8 | 1.6516 / 58.55 | element 9 |
| 18 | -28.251 | d18 | air | asphere |
| 19 | infinity | 2 | 1.54771 / 62.84 |  |
| 20 | infinity | 1 | air |  |
| 21 | infinity | 1 | 1.51633 / 64.14 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.0891E-10 | 2.96073E-13 | -8.85701E-16 | 0 |
| 14 | 0 | -1.2463E-04 | 8.3064E-06 | -9.2548E-07 | 3.7714E-08 |
| 18 | 0 | 1.2648E-04 | -1.0561E-06 | 8.2025E-09 | -4.76E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 15.78 | mm | 0.0631 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 49.99 | mm | 0.2 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.99 | mm | 0.00796 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.01 | mm | 0.00804 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent describes the diffractive surface as a thin layer with the index 1001 and the Abbe
  number -3.45, whose two faces have nearly the same radius. The layer is in the table as printed.
