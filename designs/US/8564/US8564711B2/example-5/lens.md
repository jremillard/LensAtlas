# Zoom lens, 11 elements, 4.72 to 108.36 mm, f/2.67 to 7.03

- lens: US8564711B2/example-5
- source: US8564711B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.72 to 108.36
- f_number: 2.67 to 7.03
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 6 aspheric surfaces. The focal length is 4.72 to 108.36 mm at
f/2.67 to 7.03. The table gives 5 positions.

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
| 1 | 4.72 | 2.67 | not given | 0.3 | 20.01 | 2.76 | 2.14 | 6.96 |
| 2 | 9.38 | 3.3 | not given | 5.31 | 11.37 | 5.87 | 3.74 | 6.22 |
| 3 | 20.05 | 4.06 | not given | 14.82 | 7.72 | 8.57 | 6.49 | 4.14 |
| 4 | 49.76 | 5.63 | not given | 20.45 | 2.8 | 14.65 | 8.25 | 2.51 |
| 5 | 108.36 | 7.03 | not given | 26.2 | 1.2 | 12.29 | 15.61 | 0.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.669 | 0.9 | 2.00069 / 25.46 | element 1 |
| 2 | 27.536 | 3 | 1.59282 / 68.63 | element 2 |
| 3 | infinity | 0.1 | air |  |
| 4 | 24.238 | 2.1 | 1.497 / 81.54 | element 3 |
| 5 | 61.917 | d5 | air |  |
| 6 | 31.742 | 0.4 | 1.883 / 40.8 | element 4 |
| 7 | 6.26 | 3.55 | air |  |
| 8 | -9.961 | 0.3 | 1.7432 / 49.34 | element 5, asphere |
| 9 | 26.421 | 0.3 | air | asphere |
| 10 | 15.468 | 1.92 | 1.94595 / 17.98 | element 6 |
| 11 | infinity | d11 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | 6.865 | 2.03 | 1.58913 / 61.14 | element 7, asphere |
| 14 | 2923.081 | 1.15 | air | asphere |
| 15 | 15.797 | 0.4 | 1.91082 / 35.25 | element 8 |
| 16 | 4.928 | 2.9 | 1.51633 / 64.14 | element 9 |
| 17 | -12.135 | d17 | air |  |
| 18 | -39.624 | 0.6 | 1.5254 / 56.25 | element 10 |
| 19 | 8.272 | d19 | air |  |
| 20 | 18.547 | 2.1 | 1.497 / 81.54 | element 11, asphere |
| 21 | -14.713 | d21 | air | asphere |
| 22 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 1.4E-04 | -4.21E-07 | -1.31E-07 | 0 |
| 9 | 0 | 1.8E-04 | -7.58E-08 | -1.31E-09 | -2E-09 |
| 13 | 0 | -2.03E-04 | 1.18E-05 | -8.15E-07 | 0 |
| 14 | 0 | 2.89E-04 | 1.26E-05 | -1.09E-06 | 6.59E-09 |
| 20 | 0 | -1.26E-06 | -4.38E-06 | -1.03E-09 | -1.06E-12 |
| 21 | 0 | -1.36E-08 | 4.24E-07 | -6.3E-07 | 1.82E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.72 | mm | 0.0189 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 9.38 | mm | 0.0375 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 20.05 | mm | 0.0802 | printed | lens table of Example 5 in text.md |
| f_4 | focal length | position 4 | 49.76 | mm | 0.199 | printed | lens table of Example 5 in text.md |
| f_5 | focal length | position 5 | 108.36 | mm | 0.433 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
