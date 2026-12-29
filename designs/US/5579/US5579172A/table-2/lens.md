# Zoom lens, 22 elements, 8.27 to 159.5 mm, f/1.81 to 2.45

- lens: US5579172A/table-2
- source: US5579172A
- example: Table 2, in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.27 to 159.5
- f_number: 1.81 to 2.45
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 22 elements and one
aspheric surface. The focal length is 8.27 to 159.5 mm at f/1.81 to 2.45. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d17 | d20 |
|---|---|---|---|---|---|---|
| 1 | 8.27 | 1.81 | not given | 0.5718 | 52.0518 | 5.783 |
| 2 | 40 | not given | not given | 35.7308 | 10.3298 | 12.346 |
| 3 | 159.5 | 2.45 | not given | 47.9889 | 5.3941 | 5.0236 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -319.712 | 1.9 | 1.80518 / 25.4 | element 1 |
| 2 | 178.861 | 2.35 | air |  |
| 3 | 145.496 | 0.11 | 1.49521 / 56.3 | element 2, asphere |
| 4 | 145.496 | 12.5 | 1.43875 / 95 | element 3 |
| 5 | -168.884 | 6.96 | air |  |
| 6 | 100.108 | 11.1 | 1.59319 / 67.9 | element 4 |
| 7 | -295.247 | 0.09 | air |  |
| 8 | 57.607 | 8.3 | 1.59319 / 67.9 | element 5 |
| 9 | 173.592 | d9 | air |  |
| 10 | 73.633 | 0.81 | 1.90265 / 35.8 | element 6 |
| 11 | 12.09 | 5.7 | air |  |
| 12 | -53.922 | 4.8 | 1.86074 / 23 | element 7 |
| 13 | -13.65 | 1 | 1.80411 / 46.4 | element 8 |
| 14 | 68.093 | 0.1 | air |  |
| 15 | 20.39 | 5 | 1.6175 / 30.8 | element 9 |
| 16 | -30 | 0.81 | 1.86994 / 39.8 | element 10 |
| 17 | 65.662 | d17 | air |  |
| 18 | -27.543 | 0.81 | 1.84042 / 43.3 | element 11 |
| 19 | 51 | 3.2 | 1.86074 / 23 | element 12 |
| 20 | -138.389 | d20 | air |  |
| 21 | -105.322 | 4.7 | 1.5168 / 64.1 | element 13 |
| 22 | -30.168 | 0.1 | air |  |
| 23 | 54.182 | 5.2 | 1.5186 / 70.1 | element 14 |
| 24 | -115.102 | 0.1 | air |  |
| 25 | 50.239 | 6.7 | 1.4645 / 65.8 | element 15 |
| 26 | -54 | 2 | 1.86994 / 39.8 | element 16 |
| 27 | 561.007 | 38.25 | air |  |
| 28 | 41.485 | 6.1 | 1.4645 / 65.8 | element 17 |
| 29 | -45.254 | 0.7 | air |  |
| 30 | -55.06 | 1.5 | 1.86994 / 39.8 | element 18 |
| 31 | 27.738 | 7 | 1.5168 / 64.1 | element 19 |
| 32 | -57.22 | 0.1 | air |  |
| 33 | 78.228 | 6.1 | 1.58144 / 40.8 | element 20 |
| 34 | -27.233 | 1.5 | 1.86994 / 39.8 | element 21 |
| 35 | -4389.24 | 0.1 | air |  |
| 36 | 35.109 | 5.5 | 1.4645 / 65.8 | element 22 |
| 37 | -68.189 | 10 | air |  |
| 38 | infinity | 30 | 1.60342 / 38.1 |  |
| 39 | infinity | 16.2 | 1.5168 / 64.1 |  |
| 40 | infinity | 1.27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -3.9093 | -1.6643E-07 | 2.1587E-11 | -2.7964E-14 | 7.436E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.27 | mm | 0.0331 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 159.5 | mm | 0.638 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
