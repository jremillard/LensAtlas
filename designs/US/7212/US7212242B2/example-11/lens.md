# Zoom lens, 4 elements, 4.38 to 16.9 mm, f/2.84 to 5.07

- lens: US7212242B2/example-11
- source: US7212242B2
- example: Example 11, in text.md
- type: zoom lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.38 to 16.9
- f_number: 2.84 to 5.07
- half_field_deg: 37.2 to 11.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic image pickup system". It has 4
elements and 8 aspheric surfaces. The focal length is 4.38 to 16.9 mm at f/2.84 to 5.07, with a half
field of 37.2 to 11.1 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 4.38 | 2.84 | 37.2 | 25.2 | 7.72 |
| 2 | 8.5 | 3.57 | 21.1 | 9.37 | 11.24 |
| 3 | 16.9 | 5.07 | 11.1 | 1 | 18.43 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.847 | 1.2 | 1.883 / 40.76 | element 1, asphere |
| 2 | 6.937 | 2.47 | air | asphere |
| 3 | 9.213 | 2.21 | 1.84666 / 23.78 | element 2, asphere |
| 4 | 32.046 | d4 | air | asphere |
| 5 | infinity | 0.8 | air | stop |
| 6 | 3.998 | 3.54 | 1.497 / 81.54 | element 3, asphere |
| 7 | -21.908 | 0 | air | asphere |
| 8 | -33.149 | 0.8 | 1.84666 / 23.78 | element 4, asphere |
| 9 | 17.323 | d9 | air | asphere |
| 10 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.8 | air |  |
| 12 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 13 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 9.3341E-04 | -1.30751E-05 | 6.70483E-08 |
| 2 | 0 | -6.18417E-04 | 4.1018E-05 | -7.84432E-07 |
| 3 | 0 | -1.01784E-03 | 4.66075E-06 | 1.15224E-07 |
| 4 | 0 | -3.78733E-04 | -7.08997E-06 | 1.63277E-07 |
| 6 | 0 | -8.0453E-04 | -3.34025E-05 | -6.46621E-06 |
| 7 | 0 | 2.52254E-03 | -4.58004E-04 | 3.15723E-05 |
| 8 | 0 | 7.40135E-03 | -3.03505E-04 | 1.41481E-05 |
| 9 | 0 | 8.67706E-03 | 1.94947E-04 | 2.90374E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.38 | mm | 0.0175 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 8.5 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 16.9 | mm | 0.0676 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
