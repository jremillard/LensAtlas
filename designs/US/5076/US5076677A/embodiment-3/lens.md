# Zoom lens, 8 elements, 28.8 to 68 mm, f/3.6 to 4.59

- lens: US5076677A/embodiment-3
- source: US5076677A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 68
- f_number: 3.6 to 4.59
- half_field_deg: 38.2 to 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 8 elements and one aspheric
surface. The focal length is 28.8 to 68 mm at f/3.6 to 4.59, with a half field of 38.2 to 17.6
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 | d17 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | 38.2 | 37.0103 | -0.4788 | 44.5985 |
| 2 | 50 | not given | not given | 11.504 | 7.8712 | 54.3861 |
| 3 | 68 | 4.59 | 17.6 | 2.3319 | 11.2712 | 66.3859 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 155.838 | 1.8 | 1.77279 / 49.44 | element 1 |
| 2 | 19.821 | 4.9 | air |  |
| 3 | 38.781 | 2 | 1.50137 / 56.4 | element 2, asphere |
| 4 | 22.728 | 4.4 | air |  |
| 5 | 30.993 | 5.4 | 1.68893 / 31.07 | element 3 |
| 6 | 123.147 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 45.667 | 4 | 1.6968 / 55.6 | element 4 |
| 9 | -401.126 | 0.1 | air |  |
| 10 | 34.989 | 3 | 1.49782 / 82.52 | element 5 |
| 11 | 89.594 | 0.1 | air |  |
| 12 | 23.343 | 6 | 1.5186 / 69.98 | element 6 |
| 13 | -63.582 | 7.15 | 1.90265 / 35.72 | element 7 |
| 14 | 19.33 | 2 | air |  |
| 15 | -3775.827 | 3 | 1.6172 / 54.01 | element 8 |
| 16 | -28.059 | d16 | air |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.484E-05 | 2.129E-08 | -2.238E-11 | 1.89E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
