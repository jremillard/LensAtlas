# Zoom lens, 8 elements, 6.88 to 46.29 mm, f/3.3 to 5.64

- lens: US7433132B2/example-3
- source: US7433132B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.88 to 46.29
- f_number: 3.3 to 5.64
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 8 elements and 6 aspheric surfaces. The focal length is 6.88 to
46.29 mm at f/3.3 to 5.64. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.88 | 3.3 | not given | 0.68 | 12.42 | 2.28 | 5.03 |
| 2 | 16.85 | 4.43 | not given | 7.52 | 6.96 | 8.77 | 3.69 |
| 3 | 46.29 | 5.64 | not given | 13.7 | 0.69 | 14.93 | 1.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.538 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 18.176 | 4.07 | 1.497 / 81.54 | element 2 |
| 3 | -27.449 | d3 | air | asphere |
| 4 | -11.281 | 0.9 | 1.8061 / 40.88 | element 3, asphere |
| 5 | 6.54 | 0.99 | air | asphere |
| 6 | 10.399 | 1.88 | 2.10227 / 17.1 | element 4 |
| 7 | 22.503 | d7 | air |  |
| 8 | infinity | 0.98 | air |  |
| 9 | infinity | -0.1 | air |  |
| 10 | 4.505 | 3.06 | 1.497 / 81.54 | element 5, asphere |
| 11 | -11.895 | 0.22 | air | asphere |
| 12 | 5.146 | 1.18 | 1.60342 / 38.03 | element 6 |
| 13 | 7.646 | 0.39 | 2.0033 / 28.27 | element 7 |
| 14 | 3.245 | 0.7 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 24.762 | 2.06 | 1.7433 / 49.33 | element 8, asphere |
| 17 | -66.758 | d17 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.92559E-05 | -6.29929E-08 | 2.03948E-10 | -2E-08 |
| 4 | 0.089 | 2.03912E-04 | 1.0118E-05 | -1.28824E-07 | -2E-08 |
| 5 | -0.406 | -3.8031E-04 | 1.04953E-05 | 2.2914E-07 | -2E-08 |
| 10 | -0.227 | -1.05417E-03 | -2.31881E-05 | 1.92181E-06 | -2E-08 |
| 11 | 0 | 6.50102E-04 | -2.65162E-05 | 1.92181E-06 | -2E-08 |
| 16 | 0 | 1.47469E-04 | -1.30252E-06 | 6.46852E-07 | -2E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.88 | mm | 0.0275 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 16.85 | mm | 0.0674 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 46.29 | mm | 0.185 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
