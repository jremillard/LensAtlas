# Zoom lens, 23 elements, 8.27 to 159.5 mm, f/1.82 to 2.47

- lens: US5579172A/table-13
- source: US5579172A
- example: Table 13, in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.27 to 159.5
- f_number: 1.82 to 2.47
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 23 elements and 2
aspheric surfaces. The focal length is 8.27 to 159.5 mm at f/1.82 to 2.47. The table gives 3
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

| position | focal length | F-number | half field (deg) | d9 | d18 | d21 |
|---|---|---|---|---|---|---|
| 1 | 8.27 | 1.82 | not given | 0.6829 | 51.8105 | 5.783 |
| 2 | 40 | not given | not given | 35.8419 | 10.0885 | 12.346 |
| 3 | 159.5 | 2.47 | not given | 48.1 | 5.1527 | 5.0236 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -338.098 | 1.9 | 1.80518 / 25.4 | element 1 |
| 2 | 176.389 | 2.35 | air |  |
| 3 | 149.303 | 0.11 | 1.49521 / 56.3 | element 2, asphere |
| 4 | 149.303 | 12.5 | 1.43875 / 95 | element 3 |
| 5 | -168.564 | 7.12 | air |  |
| 6 | 106.006 | 10.5 | 1.59319 / 67.9 | element 4 |
| 7 | -334.501 | 0.09 | air |  |
| 8 | 57.807 | 8.9 | 1.59319 / 67.9 | element 5 |
| 9 | 212.218 | d9 | air |  |
| 10 | 84.275 | 0.81 | 1.90265 / 35.8 | element 6 |
| 11 | 12.677 | 5.2 | air |  |
| 12 | -83.378 | 4.8 | 1.86074 / 23 | element 7 |
| 13 | -15.865 | 0.81 | 1.80411 / 46.4 | element 8 |
| 14 | 29.559 | 0.18 | 1.49521 / 56.3 | element 9 |
| 15 | 29.559 | 0.1 | air | asphere |
| 16 | 21.07 | 5.5 | 1.6175 / 30.8 | element 10 |
| 17 | -17.717 | 0.81 | 1.86994 / 39.8 | element 11 |
| 18 | -365.556 | d18 | air |  |
| 19 | -27.543 | 0.81 | 1.84042 / 43.3 | element 12 |
| 20 | 51 | 3.2 | 1.86074 / 23 | element 13 |
| 21 | -138.389 | d21 | air |  |
| 22 | -105.322 | 4.7 | 1.5168 / 64.1 | element 14 |
| 23 | -30.168 | 0.1 | air |  |
| 24 | 54.182 | 5.2 | 1.5186 / 70.1 | element 15 |
| 25 | -115.102 | 0.1 | air |  |
| 26 | 50.239 | 6.7 | 1.4645 / 65.8 | element 16 |
| 27 | -54 | 2 | 1.86994 / 39.8 | element 17 |
| 28 | 561.007 | 38.25 | air |  |
| 29 | 41.485 | 6.1 | 1.4645 / 65.8 | element 18 |
| 30 | -45.254 | 0.7 | air |  |
| 31 | -55.06 | 1.5 | 1.86994 / 39.8 | element 19 |
| 32 | 27.738 | 7 | 1.5168 / 64.1 | element 20 |
| 33 | -57.22 | 0.1 | air |  |
| 34 | 78.228 | 6.1 | 1.58144 / 40.8 | element 21 |
| 35 | -27.233 | 1.5 | 1.86994 / 39.8 | element 22 |
| 36 | -4389.24 | 0.1 | air |  |
| 37 | 35.109 | 5.5 | 1.4645 / 65.8 | element 23 |
| 38 | -68.189 | 10 | air |  |
| 39 | infinity | 30 | 1.60342 / 38.1 |  |
| 40 | infinity | 16.2 | 1.5168 / 64.1 |  |
| 41 | infinity | 1.27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -3.9187 | -1.6634E-07 | 2.3628E-11 | -2.7906E-14 | 8.0568E-18 |
| 15 | 0 | -1.2873E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.27 | mm | 0.0331 | printed | lens table of Table 13 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Table 13 in text.md |
| f_3 | focal length | position 3 | 159.5 | mm | 0.638 | printed | lens table of Table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
