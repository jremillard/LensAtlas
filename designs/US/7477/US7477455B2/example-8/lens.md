# Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.35 to 5.04

- lens: US7477455B2/example-8
- source: US7477455B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 3.35 to 5.04
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus". It has 9 elements and 6 aspheric surfaces. The focal length is 5.06 to 24.29 mm at
f/3.35 to 5.04, with a half field of 37 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.35 | 37 | 0.41 | 12 | 2.68 | 2.72 |
| 2 | 12 | 4.74 | not given | 5.3 | 4.61 | 7.64 | 3.01 |
| 3 | 24.29 | 5.04 | not given | 13.41 | 1.01 | 8.8 | 2.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.788 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 34.731 | 0.1 | air |  |
| 3 | 22.985 | 3.37 | 1.76802 / 49.24 | element 2 |
| 4 | -50.567 | d4 | air | asphere |
| 5 | -20.487 | 0.79 | 1.816 / 46.62 | element 3, asphere |
| 6 | 9.884 | 2.22 | air | asphere |
| 7 | 70.464 | 0.63 | 1.883 / 40.76 | element 4 |
| 8 | 9.646 | 0.91 | air |  |
| 9 | 12.058 | 2.36 | 2.0017 / 20.64 | element 5 |
| 10 | 67.597 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 4.645 | 2.7 | 1.58913 / 61.14 | element 6, asphere |
| 13 | -15.738 | 0.1 | air | asphere |
| 14 | 5.529 | 1.38 | 1.58913 / 61.14 | element 7 |
| 15 | 19.257 | 0.8 | 2.00069 / 25.46 | element 8 |
| 16 | 3.259 | d16 | air |  |
| 17 | 17.614 | 2.07 | 1.7433 / 49.33 | element 9, asphere |
| 18 | -29.172 | d18 | air |  |
| 19 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.95805E-05 | 2.91112E-08 | -9.5533E-10 | 5.71525E-12 |
| 5 | 0 | 5.29501E-04 | -8.13711E-06 | 5.21813E-08 | -4.87138E-12 |
| 6 | 0 | 2.09762E-04 | 2.40159E-05 | -1.17146E-06 | 1.57738E-08 |
| 12 | 0 | -5.44839E-04 | 7.90927E-06 | 7.43718E-06 | -1.34862E-07 |
| 13 | 0 | 1.53477E-03 | 4.249E-05 | 2.22092E-05 | -1.36435E-06 |
| 17 | 0 | 1.37155E-05 | 2.75209E-05 | -1.39522E-06 | 2.73642E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
