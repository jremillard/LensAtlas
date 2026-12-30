# Zoom lens, 11 elements, 4.67 to 107.28 mm, f/3.45 to 6.49

- lens: US8564711B2/example-4
- source: US8564711B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.67 to 107.28
- f_number: 3.45 to 6.49
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 9 aspheric surfaces. The focal length is 4.67 to 107.28 mm at
f/3.45 to 6.49. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.67 | 3.45 | not given | 0.3 | 23.5 | 2.15 | 2.62 | 6.84 |
| 2 | 9.78 | 4.29 | not given | 6.37 | 13.06 | 4.12 | 4.73 | 6.94 |
| 3 | 20.9 | 5.13 | not given | 16.38 | 8.38 | 6.45 | 7.28 | 4.89 |
| 4 | 49.82 | 7.16 | not given | 21.82 | 3.41 | 9.72 | 11.8 | 5.38 |
| 5 | 107.28 | 6.49 | not given | 30.94 | 1.2 | 6.43 | 13.83 | 4.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.71 | 0.9 | 2.00069 / 25.46 | element 1 |
| 2 | 28.412 | 3 | 1.497 / 81.54 | element 2 |
| 3 | -1812.198 | 0.1 | air |  |
| 4 | 27.281 | 1.8 | 1.59282 / 68.63 | element 3 |
| 5 | 68.974 | d5 | air |  |
| 6 | 31.9 | 0.4 | 1.883 / 40.8 | element 4 |
| 7 | 6.138 | 3.83 | air |  |
| 8 | -11.729 | 0.3 | 1.7432 / 49.34 | element 5, asphere |
| 9 | 31.039 | 0.3 | air | asphere |
| 10 | 16.533 | 1.43 | 1.94595 / 17.98 | element 6 |
| 11 | infinity | d11 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | 6.078 | 2.62 | 1.58913 / 61.14 | element 7, asphere |
| 14 | 277.137 | 0.64 | air | asphere |
| 15 | 14.569 | 0.4 | 1.91082 / 35.25 | element 8 |
| 16 | 4.451 | 2.4 | 1.51633 / 64.14 | element 9 |
| 17 | -13.486 | d17 | air | asphere |
| 18 | -50.602 | 0.6 | 1.5254 / 56.25 | element 10, asphere |
| 19 | 7.176 | d19 | air | asphere |
| 20 | 18.439 | 2.1 | 1.497 / 81.54 | element 11, asphere |
| 21 | -22.666 | d21 | air | asphere |
| 22 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 5.29E-06 | -1.03E-07 | -1.45E-07 | 0 |
| 9 | 0 | 1.47E-05 | 1.08E-06 | -5.23E-08 | 0 |
| 13 | 0 | -1.92E-04 | 5.35E-07 | 7.65E-07 | 0 |
| 14 | 0 | 4.66E-04 | 1.11E-05 | 4.23E-07 | 6.66E-08 |
| 17 | 0 | -1.64E-05 | -1.51E-07 | -6.78E-07 | 0 |
| 18 | 0 | 4.57E-06 | -1.54E-05 | 1.19E-06 | 0 |
| 19 | 0 | -2.52E-05 | -7.3E-06 | -3.07E-07 | 0 |
| 20 | 0 | 1.02E-04 | 1.06E-05 | -2.73E-11 | 5.92E-11 |
| 21 | 0 | -6.63E-06 | 1.18E-05 | 2.57E-12 | -2.3E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.67 | mm | 0.0187 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 9.78 | mm | 0.0391 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 20.9 | mm | 0.0836 | printed | lens table of Example 4 in text.md |
| f_4 | focal length | position 4 | 49.82 | mm | 0.199 | printed | lens table of Example 4 in text.md |
| f_5 | focal length | position 5 | 107.28 | mm | 0.429 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
