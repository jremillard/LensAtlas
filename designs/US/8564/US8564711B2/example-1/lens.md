# Zoom lens, 11 elements, 4.56 to 104.69 mm, f/3.05 to 7

- lens: US8564711B2/example-1
- source: US8564711B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.56 to 104.69
- f_number: 3.05 to 7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 8 aspheric surfaces. The focal length is 4.56 to 104.69 mm at
f/3.05 to 7. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.56 | 3.05 | not given | 0.3 | 19 | 4.85 | 2.03 | 5.63 |
| 2 | 10.55 | 4.36 | not given | 6.2 | 11.68 | 8.79 | 6.78 | 3.5 |
| 3 | 20.53 | 5.23 | not given | 14.2 | 8.8 | 11.46 | 8.43 | 2.11 |
| 4 | 50.01 | 6.88 | not given | 20.2 | 4.21 | 19.7 | 7.87 | 0.6 |
| 5 | 104.69 | 7 | not given | 26 | 1.2 | 18.95 | 9.09 | 1.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.119 | 0.9 | 1.90366 / 31.32 | element 1 |
| 2 | 25.36 | 0.3 | air |  |
| 3 | 29.319 | 2.55 | 1.497 / 81.54 | element 2 |
| 4 | infinity | 0.1 | air |  |
| 5 | 21.488 | 2.6 | 1.59282 / 68.63 | element 3 |
| 6 | 154.577 | d6 | air |  |
| 7 | 31.089 | 0.4 | 1.883 / 40.8 | element 4 |
| 8 | 5.671 | 3.2 | air |  |
| 9 | -7.867 | 0.4 | 1.76802 / 49.24 | element 5, asphere |
| 10 | 79.913 | 0.3 | air | asphere |
| 11 | 18.811 | 1.35 | 1.94595 / 17.98 | element 6 |
| 12 | -71.988 | d12 | air |  |
| 13 | infinity | 0 | air | stop |
| 14 | 7.104 | 2.01 | 1.58313 / 59.38 | element 7, asphere |
| 15 | -146.825 | 1.56 | air | asphere |
| 16 | 20.368 | 0.4 | 1.91082 / 35.25 | element 8 |
| 17 | 5.13 | 2.55 | 1.51633 / 64.14 | element 9 |
| 18 | -12.636 | d18 | air |  |
| 19 | -30.222 | 0.6 | 1.5254 / 56.25 | element 10, asphere |
| 20 | 14.203 | d20 | air |  |
| 21 | 25.573 | 2 | 1.497 / 81.54 | element 11, asphere |
| 22 | -13.12 | d22 | air | asphere |
| 23 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.37 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|
| 9 | 0 | 6.06E-04 | -2.51E-05 | 5.71E-07 | 0 | 0 | 0 | 0 |
| 10 | 0 | 6.33E-04 | -3.6E-05 | 1.39E-06 | -1.91E-08 | 0 | 0 | 0 |
| 14 | 0 | -2.69E-04 | 4.44E-06 | -9.03E-07 | -1.64E-08 | 0 | 0 | 0 |
| 15 | 0 | 1.18E-04 | 6.27E-06 | -1.41E-06 | 0 | 0 | 0 | 0 |
| 19 | 0 | -7.75E-05 | 1.52E-08 | 7.45E-07 | 0 | 0 | 0 | 0 |
| 21 | 0 | -9.48E-05 | 3.26E-05 | 5.71E-11 | 0 | 0 | 0 | 0 |
| 22 | 0 | 1.03E-06 | 4.46E-05 | -1.72E-10 | 0 | 0 | 0 | 0 |
| 26 | 0 | 0 | 0 | 0 | 0 | 1.9E+01 | 4.85E+00 | 2.03E+00 |

| surface | A22 |
|---|---|
| 9 | 0 |
| 10 | 0 |
| 14 | 0 |
| 15 | 0 |
| 19 | 0 |
| 21 | 0 |
| 22 | 0 |
| 26 | 5.63E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.56 | mm | 0.0182 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 10.55 | mm | 0.0422 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 20.53 | mm | 0.0821 | printed | lens table of Example 1 in text.md |
| f_4 | focal length | position 4 | 50.01 | mm | 0.2 | printed | lens table of Example 1 in text.md |
| f_5 | focal length | position 5 | 104.69 | mm | 0.419 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
