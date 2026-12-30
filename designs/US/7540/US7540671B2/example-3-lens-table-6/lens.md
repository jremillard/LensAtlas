# Zoom lens, 6 elements, 4.4 to 8.8 mm, f/2.8 to 4.1

- lens: US7540671B2/example-3-lens-table-6
- source: US7540671B2
- example: Example 3 lens table 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 8.8
- f_number: 2.8 to 4.1
- half_field_deg: 32.9 to 15.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Variable-power optical system and electronic
device using same". It has 6 elements and 3 aspheric surfaces. The focal length is 4.4 to 8.8 mm at
f/2.8 to 4.1, with a half field of 32.9 to 15.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.4 | 2.8 | 32.9 | 3.26 | 1.88 | 0.75206 |
| 2 | 6.2 | 3.3 | 21.8 | 1.43 | 3.18 | 0.733496 |
| 3 | 8.8 | 4.1 | 15.4 | 0.14 | 4.99 | 0.715075 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.951 | 0.6 | 1.6779 / 55.34 | element 1, asphere |
| 2 | 6.574 | 0.64 | 1.84666 / 23.78 | element 2 |
| 3 | 15.485 | d3 | air |  |
| 4 | infinity | 0.1 | air | stop |
| 5 | 4.706 | 0.69 | 1.6935 / 53.21 | element 3, asphere |
| 6 | -6.848 | 0.17 | air |  |
| 7 | 6.792 | 0.92 | 1.8061 / 40.92 | element 4 |
| 8 | -2.029 | 0.6 | 1.68893 / 31.07 | element 5 |
| 9 | 2.447 | d9 | air |  |
| 10 | -5.488 | 0.77 | 1.68893 / 31.07 | element 6 |
| 11 | -3.434 | 1.78 | air | asphere |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.615 | -1.30227E-03 | -7.90797E-04 | 2.03424E-04 | -1.31727E-04 |
| 5 | -3.406 | -3.94764E-03 | -7.90797E-04 | 2.03424E-04 | -1.31727E-04 |
| 11 | -0.035 | 3.45595E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | lens table of Example 3 lens table 6 in text.md |
| f_2 | focal length | position 2 | 6.2 | mm | 0.051 | printed | lens table of Example 3 lens table 6 in text.md |
| f_3 | focal length | position 3 | 8.8 | mm | 0.051 | printed | lens table of Example 3 lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
