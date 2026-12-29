# Zoom lens, 22 elements, 8.75 to 127 mm, f/1.72 to 2.24

- lens: US5579172A/embodiment-5
- source: US5579172A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.75 to 127
- f_number: 1.72 to 2.24
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 22 elements and one
aspheric surface. The focal length is 8.75 to 127 mm at f/1.72 to 2.24. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d17 | d20 |
|---|---|---|---|---|---|---|
| 1 | 8.75 | 1.72 | not given | 0.7326 | 39.0272 | 7.5525 |
| 2 | 40 | not given | not given | 30.3323 | 5.3495 | 11.6305 |
| 3 | 127 | 2.24 | not given | 39.7802 | 3.4605 | 4.0715 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 258.52 | 1.9 | 1.80518 / 25.4 | element 1 |
| 2 | 75.152 | 4.2 | air |  |
| 3 | 104.187 | 9.8 | 1.43875 / 95 | element 2 |
| 4 | -231.99 | 7.14 | air |  |
| 5 | 69.494 | 9.6 | 1.59319 / 67.9 | element 3 |
| 6 | -1086.331 | 0.1 | air |  |
| 7 | 49.052 | 7.2 | 1.59319 / 67.9 | element 4 |
| 8 | 141.789 | d8 | air |  |
| 9 | 207.24 | 0.9 | 1.90265 / 35.8 | element 5 |
| 10 | 12.285 | 5.15 | air |  |
| 11 | -32.608 | 2.4 | 1.86074 / 23 | element 6 |
| 12 | -19.442 | 0.9 | 1.7481 / 52.3 | element 7 |
| 13 | 34.147 | 0.25 | 1.49521 / 56.3 | element 8 |
| 14 | 34.147 | 0.1 | air | asphere |
| 15 | 27.894 | 6.3 | 1.6175 / 30.8 | element 9 |
| 16 | -12.097 | 1 | 1.84042 / 43.3 | element 10 |
| 17 | -32.704 | d17 | air |  |
| 18 | -25.915 | 0.9 | 1.80411 / 46.4 | element 11 |
| 19 | 46.251 | 2.45 | 1.86074 / 23 | element 12 |
| 20 | -218.445 | d20 | air |  |
| 21 | -64.851 | 2.65 | 1.4645 / 65.8 | element 13 |
| 22 | -30.855 | 0.1 | air |  |
| 23 | 63.447 | 3.85 | 1.4645 / 65.8 | element 14 |
| 24 | -121.631 | 0.1 | air |  |
| 25 | 55.649 | 7.55 | 1.4645 / 65.8 | element 15 |
| 26 | -35.301 | 1.7 | 1.84042 / 43.3 | element 16 |
| 27 | -81.021 | 35.65 | air |  |
| 28 | 36.304 | 6.4 | 1.4645 / 65.8 | element 17 |
| 29 | -55.538 | 0.7 | air |  |
| 30 | -78.12 | 1.5 | 1.86994 / 39.8 | element 18 |
| 31 | 27.413 | 7.2 | 1.4645 / 65.8 | element 19 |
| 32 | -52.585 | 0.1 | air |  |
| 33 | 204.963 | 5.3 | 1.51454 / 54.6 | element 20 |
| 34 | -27.126 | 1.5 | 1.86994 / 39.8 | element 21 |
| 35 | -81.659 | 0.1 | air |  |
| 36 | 29.462 | 4.6 | 1.4645 / 65.8 | element 22 |
| 37 | -957.377 | 10 | air |  |
| 38 | infinity | 30 | 1.60342 / 38.1 |  |
| 39 | infinity | 16.2 | 1.5168 / 64.1 |  |
| 40 | infinity | 1.32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | -3.8436E-05 | 1.4528E-08 | -7.3974E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.75 | mm | 0.035 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 127 | mm | 0.508 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
