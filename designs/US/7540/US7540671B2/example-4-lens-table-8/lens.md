# Zoom lens, 7 elements, 4.4 to 8.8 mm, f/2.8 to 4.3

- lens: US7540671B2/example-4-lens-table-8
- source: US7540671B2
- example: Example 4 lens table 8, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 8.8
- f_number: 2.8 to 4.3
- half_field_deg: 33.5 to 15.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Variable-power optical system and electronic
device using same". It has 7 elements and 4 aspheric surfaces. The focal length is 4.4 to 8.8 mm at
f/2.8 to 4.3, with a half field of 33.5 to 15.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 |
|---|---|---|---|---|---|---|
| 1 | 4.4 | 2.8 | 33.5 | 2.76 | 0.65 | 0.722465 |
| 2 | 6.2 | 3.4 | 22.2 | 1.21 | 1.78 | 0.689262 |
| 3 | 8.8 | 4.3 | 15.8 | 0.1 | 3.33 | 0.687476 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.328 | 0.6 | 1.6935 / 53.21 | element 1 |
| 2 | 3.092 | 1.03 | 1.81474 / 37.03 | element 2 |
| 3 | 11.872 | d3 | air |  |
| 4 | 3.024 | 1.08 | 1.6935 / 53.21 | element 3, asphere |
| 5 | 36.382 | 0.12 | air |  |
| 6 | infinity | 0.1 | air | stop |
| 7 | 4.427 | 0.99 | 1.788 / 47.37 | element 4, asphere |
| 8 | -7.29 | 1.2 | 1.84666 / 23.78 | element 5 |
| 9 | 3.68 | d9 | air | asphere |
| 10 | -7.523 | 1.2 | 1.8061 / 40.92 | element 6 |
| 11 | -2.849 | 0.16 | air |  |
| 12 | -2.632 | 1.16 | 1.497 / 81.54 | element 7 |
| 13 | -6.396 | 0.79 | air | asphere |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0.396 | 2.09373E-03 | -1.62524E-04 | 2.20952E-04 | -2.31731E-05 |
| 7 | -8.236 | 1.6063E-03 | -3.38827E-03 | -3.72604E-04 | 0 |
| 9 | 0.344 | 8.07095E-03 | -7.93864E-04 | 0 | 0 |
| 13 | 0 | 3.88351E-03 | -5.71375E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | lens table of Example 4 lens table 8 in text.md |
| f_2 | focal length | position 2 | 6.2 | mm | 0.051 | printed | lens table of Example 4 lens table 8 in text.md |
| f_3 | focal length | position 3 | 8.8 | mm | 0.051 | printed | lens table of Example 4 lens table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
