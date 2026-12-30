# Zoom lens, 8 elements, 6.88 to 46.28 mm, f/3.3 to 5.72

- lens: US7433132B2/example-4
- source: US7433132B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.88 to 46.28
- f_number: 3.3 to 5.72
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 8 elements and 6 aspheric surfaces. The focal length is 6.88 to
46.28 mm at f/3.3 to 5.72. The table gives 3 positions.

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
| 1 | 6.88 | 3.3 | not given | 0.86 | 12.34 | 2.15 | 5.07 |
| 2 | 16.85 | 4.45 | not given | 7.53 | 6.75 | 8.73 | 3.69 |
| 3 | 46.28 | 5.72 | not given | 13.7 | 0.63 | 15.24 | 1.43 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.479 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 16.826 | 4.06 | 1.497 / 81.54 | element 2 |
| 3 | -32.919 | d3 | air | asphere |
| 4 | -11.994 | 0.91 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 6.532 | 0.78 | air | asphere |
| 6 | 8.849 | 1.86 | 1.92286 / 18.9 | element 4 |
| 7 | 21.254 | d7 | air |  |
| 8 | infinity | 0.98 | air |  |
| 9 | infinity | -0.1 | air |  |
| 10 | 5.038 | 3.14 | 1.497 / 81.54 | element 5, asphere |
| 11 | -11.062 | 0.29 | air | asphere |
| 12 | 5.13 | 1.25 | 1.60342 / 38.03 | element 6 |
| 13 | 8.213 | 0.39 | 2.0033 / 28.27 | element 7 |
| 14 | 3.497 | 0.7 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 22.108 | 1.98 | 1.7433 / 49.33 | element 8, asphere |
| 17 | -144.779 | d17 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.03379E-05 | -5.30314E-08 | 2.38853E-10 | -2E-08 |
| 4 | 0.089 | -4.93344E-05 | 1.67517E-05 | -1.98391E-07 | -2E-08 |
| 5 | -0.406 | -4.16293E-04 | 9.24712E-06 | 4.77141E-07 | -2E-08 |
| 10 | -0.227 | -8.15716E-04 | -2.26164E-05 | 1.87547E-06 | -2E-08 |
| 11 | 0 | 6.46494E-04 | -3.54167E-05 | 1.87547E-06 | -2E-08 |
| 16 | 0 | 2.61106E-04 | -1.49917E-06 | 6.34056E-07 | -2E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.88 | mm | 0.0275 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 16.85 | mm | 0.0674 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 46.28 | mm | 0.185 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
