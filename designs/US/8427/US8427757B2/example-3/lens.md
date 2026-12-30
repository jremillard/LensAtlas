# Zoom lens, 13 elements, 5.11 to 48.86 mm, f/3.87 to 6.77

- lens: US8427757B2/example-3
- source: US8427757B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.11 to 48.86
- f_number: 3.87 to 6.77
- half_field_deg: 40.77 to 4.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus". It has 13 elements
and 8 aspheric surfaces. The focal length is 5.11 to 48.86 mm at f/3.87 to 6.77, with a half field
of 40.77 to 4.17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.11 | 3.87 | 40.77 | 1 | 15.04 | 6.65 | 4 |
| 2 | not given | 5.94 | 13.115 | 9.49 | 6.55 | 3.17 | 7.48 |
| 3 | 48.86 | 6.77 | 4.17 | 15.58 | 0.46 | 2.62 | 8.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.704 | 0.3 | 2.00069 / 25.46 | element 1 |
| 2 | 15.106 | 2.4 | air |  |
| 3 | infinity | 12 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.21 | air |  |
| 5 | -452.617 | 1.55 | 1.7432 / 49.34 | element 2, asphere |
| 6 | -22.245 | 0.2 | air | asphere |
| 7 | 14.601 | 2.87 | 1.497 / 81.54 | element 3, asphere |
| 8 | -44.75 | d8 | air |  |
| 9 | -7.957 | 0.3 | 1.902 / 25.1 | element 4, asphere |
| 10 | 9.394 | 0.5 | air | asphere |
| 11 | 13.84 | 2.16 | 1.94595 / 17.98 | element 5 |
| 12 | -7.607 | 0.3 | 1.883 / 40.76 | element 6 |
| 13 | 14.935 | d13 | air |  |
| 14 | 10.223 | 1.59 | 1.61881 / 63.85 | element 7, asphere |
| 15 | -54.29 | 0.2 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | 13.203 | 3.35 | 1.497 / 81.54 | element 8, asphere |
| 18 | -5.267 | 0.3 | 1.85026 / 32.27 | element 9 |
| 19 | -8.568 | d19 | air |  |
| 20 | -146.414 | 0.3 | 2.00069 / 25.46 | element 10 |
| 21 | 3.956 | 2.56 | 1.51633 / 64.14 | element 11 |
| 22 | 16.344 | 5.2 | air |  |
| 23 | 18.61 | 0.3 | 1.788 / 47.37 | element 12 |
| 24 | 9.192 | 3.15 | 2.00069 / 25.46 | element 13 |
| 25 | -19.913 | 0.2 | air |  |
| 26 | infinity | 0.5 | 1.5488 / 67 |  |
| 27 | infinity | 0.5 | air |  |
| 28 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 4.82463E-06 | 6.24121E-08 | 1.52374E-09 | 4.43258E-11 |
| 6 | 0 | -3.40987E-06 | -3.46333E-08 | 7.48512E-10 | 6.07917E-11 |
| 7 | 0 | -2.26288E-05 | -1.85396E-07 | -6.29694E-12 | 0 |
| 9 | -0.584 | 9.63695E-04 | -1.35363E-05 | 5.51676E-07 | 0 |
| 10 | 0 | 1.00835E-04 | -7.08715E-06 | 1.3614E-06 | 0 |
| 14 | 1.951 | -4.2267E-04 | -9.35277E-06 | 2.78772E-07 | 0 |
| 15 | 25.729 | -4.50452E-06 | -6.1108E-06 | 5.09284E-07 | 0 |
| 17 | 0.433 | -2.75465E-04 | 4.07411E-06 | 3.2423E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.11 | mm | 0.0204 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 48.86 | mm | 0.195 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
