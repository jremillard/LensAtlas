# Zoom lens, 9 elements, 5.524 to 15.914 mm, f/2.78 to 4.21

- lens: USRE40582E/example-8
- source: USRE40582E
- example: Example 8, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.524 to 15.914
- f_number: 2.78 to 4.21
- half_field_deg: 33.52 to 11.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens system". It has 9 elements and one
aspheric surface. The focal length is 5.524 to 15.914 mm at f/2.78 to 4.21, with a half field of
33.52 to 11.86 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.524 | 2.784 | 33.52 | 0.6836 | 8.4251 | 5.3747 | 1.9272 | 5.082329 |
| 2 | 9.537 | 3.389 | not given | 4.781 | 4.3267 | 3.2145 | 3.5002 | 5.670727 |
| 3 | 15.914 | 4.215 | 11.86 | 7.8162 | 1.3 | 0.936 | 3.547 | 7.902924 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.1384 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 12.8515 | 5.173 | 1.60311 / 60.64 | element 2 |
| 3 | 229.0224 | d3 | air |  |
| 4 | 41.3044 | 0.7827 | 1.6516 / 58.55 | element 3 |
| 5 | 5.1749 | 3.535 | air |  |
| 6 | -33.2963 | 0.7 | 1.56384 / 60.67 | element 4 |
| 7 | 20.7633 | -0.0132 | air |  |
| 8 | 8.2198 | 1.7596 | 1.80518 / 25.42 | element 5 |
| 9 | 13.1948 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 12.3402 | 3.6983 | 1.6779 / 55.34 | element 6, asphere |
| 12 | -11.8524 | 0.858 | air |  |
| 13 | 11.4834 | 2.355 | 1.60311 / 60.64 | element 7 |
| 14 | -18.6404 | 0.1297 | air |  |
| 15 | 48.4996 | 0.7 | 1.84666 / 23.78 | element 8 |
| 16 | 5.5496 | d16 | air |  |
| 17 | 14.2502 | 1.7219 | 1.58913 / 61.14 | element 9 |
| 18 | -86.9086 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.2184 | -7.1086E-04 | 2.9893E-05 | -3.3152E-06 | 1.3762E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.524 | mm | 0.0221 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 9.537 | mm | 0.0381 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 15.914 | mm | 0.0637 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A10 of surface 11 is printed "= = 1.3762". It is taken as positive: with it real rays 19 degrees
  off the axis focus to 0.006 mm, with a minus sign to 0.23 mm.
- Example 6 is the same lens with rounded numbers.
- The half fields of the first and last position are from the text of the patent, which gives the full
  angles 67.04 and 23.72 degrees.
