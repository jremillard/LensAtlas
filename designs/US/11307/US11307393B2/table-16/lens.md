# Zoom lens, 18 elements, 16.4 to 48.5 mm, f/2.9

- lens: US11307393B2/table-16
- source: US11307393B2
- example: Table 16, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 48.5
- f_number: 2.9
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH COMPANY, LTD. from the patent "Zoom lens system, interchangeable lens, and
imaging apparatus". It has 18 elements and 4 aspheric surfaces. The focal length is 16.4 to 48.5 mm
at f/2.9, with a half field of 42 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d20 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 2.9 | 42 | 1 | 6.696 | 23.511 | 1.5 | 9.848 | 37.498001 |
| 2 | 28.2 | 2.9 | not given | 2.967 | 8.038 | 6.739 | 7.349 | 4.039 | 52.385678 |
| 3 | 48.5 | 2.9 | not given | 32.172 | 8.363 | 1.5 | 9.848 | 1.5 | 62.836687 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2692.178 | 2.37 | 1.84666 / 23.78 | element 1 |
| 2 | 151.356 | 5.1 | 1.804 / 46.53 | element 2 |
| 3 | 3686.73 | 0.15 | air |  |
| 4 | 71.758 | 6.39 | 1.755 / 52.32 | element 3 |
| 5 | 233.756 | d5 | air |  |
| 6 | 78.496 | 0.05 | 1.5297 / 42.7 | element 4, asphere |
| 7 | 57.064 | 1.5 | 1.83481 / 42.74 | element 5 |
| 8 | 15.892 | 9.04 | air |  |
| 9 | -91.408 | 1.4 | 1.6968 / 55.53 | element 6 |
| 10 | 27.396 | 6.42 | 1.68948 / 31.02 | element 7 |
| 11 | -103.276 | d11 | air | asphere |
| 12 | -27.881 | 1 | 1.53775 / 74.7 | element 8 |
| 13 | 80.466 | 2.98 | 1.90366 / 31.34 | element 9 |
| 14 | -1034.624 | d14 | air |  |
| 15 | 34.665 | 6.01 | 1.55332 / 71.68 | element 10 |
| 16 | -68.601 | 1 | air |  |
| 17 | infinity | 2.3 | air | stop |
| 18 | 52.301 | 6.32 | 1.61881 / 63.85 | element 11, asphere |
| 19 | -32.784 | 3.48 | 1.84666 / 23.78 | element 12 |
| 20 | -73.735 | d20 | air |  |
| 21 | -437.375 | 1.4 | 2.001 / 29.13 | element 13 |
| 22 | 69.701 | 1.67 | air |  |
| 23 | -103.385 | 1.4 | 1.8061 / 40.93 | element 14 |
| 24 | 27.165 | 3.97 | 1.94595 / 17.98 | element 15 |
| 25 | 166.724 | d25 | air |  |
| 26 | 104.775 | 1.4 | 1.84666 / 23.78 | element 16 |
| 27 | 26.064 | 6.25 | 1.497 / 81.54 | element 17 |
| 28 | -52.988 | 0.15 | air |  |
| 29 | 46.59 | 6.2 | 1.4971 / 81.56 | element 18, asphere |
| 30 | -51.757 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.09778E-05 | -1.68183E-08 | 1.45658E-11 | -1.22128E-14 |
| 11 | 44.65936 | 1.20183E-06 | 1.13729E-08 | -2.02364E-10 | 7.90405E-13 |
| 18 | 0 | -8.72559E-06 | -8.20277E-09 | -1.07667E-12 | -3.25462E-14 |
| 29 | 0 | -3.33429E-06 | 1.13062E-08 | -4.50608E-11 | 1.15988E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | lens table of Table 16 in text.md |
| f_2 | focal length | position 2 | 28.2 | mm | 0.113 | printed | lens table of Table 16 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Table 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
