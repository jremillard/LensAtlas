# Zoom lens, 7 elements, 4.4 to 8.8 mm, f/2.8 to 4.1

- lens: US7540671B2/example-4
- source: US7540671B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 8.8
- f_number: 2.8 to 4.1
- half_field_deg: 33.1 to 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Variable-power optical system and electronic
device using same". It has 7 elements and 4 aspheric surfaces. The focal length is 4.4 to 8.8 mm at
f/2.8 to 4.1, with a half field of 33.1 to 15.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 |
|---|---|---|---|---|---|---|
| 1 | 4.4 | 2.8 | 33.1 | 3.63 | 2.14 | 0.708588 |
| 2 | 6.2 | 3.3 | 22.1 | 1.58 | 3.59 | 0.704131 |
| 3 | 8.8 | 4.1 | 15.6 | 0.14 | 5.65 | 0.677339 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.544 | 0.6 | 1.6935 / 53.21 | element 1 |
| 2 | 5.795 | 0.44 | air | asphere |
| 3 | 7.279 | 0.67 | 1.84666 / 23.78 | element 2 |
| 4 | 19.919 | d4 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 3.655 | 1.38 | 1.6935 / 53.21 | element 3, asphere |
| 7 | -14.166 | 0.1 | air |  |
| 8 | 9.263 | 0.99 | 1.788 / 47.37 | element 4, asphere |
| 9 | -2.793 | 0.6 | 1.68893 / 31.07 | element 5 |
| 10 | 3.038 | d10 | air |  |
| 11 | 44.064 | 1.6 | 1.788 / 47.37 | element 6 |
| 12 | -4.323 | 0.16 | air |  |
| 13 | -3.912 | 1.6 | 1.51633 / 64.14 | element 7 |
| 14 | -18.192 | 0.1 | air | asphere |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.856 | -5.31098E-04 | 2.90922E-04 | -6.35097E-05 | 5.38366E-06 |
| 6 | 0.057 | -2.33967E-04 | 6.09317E-06 | 8.12573E-05 | -1.66984E-05 |
| 8 | -33.94 | -1.48982E-03 | -1.35589E-03 | 0 | 0 |
| 14 | 0 | 7.17227E-03 | -6.2367E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 6.2 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 8.8 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
