# Zoom lens, 10 elements, 5.08 to 48.74 mm, f/3.4 to 5.6

- lens: US7450316B2/example-4
- source: US7450316B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.08 to 48.74
- f_number: 3.4 to 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 10 elements and 7 aspheric surfaces. The focal length is 5.08 to 48.74 mm at
f/3.4 to 5.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.08 | 3.4 | not given | 0.7 | 16.52 | 3.66 | 2.5 |
| 2 | 15.02 | 3.91 | not given | 8.42 | 7.12 | 12.2 | 1.78 |
| 3 | 48.74 | 5.6 | not given | 18.16 | 0.6 | 21.5 | 1.78 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.493 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 17.925 | 0.34 | air |  |
| 3 | 20.098 | 3.09 | 1.7725 / 49.6 | element 2 |
| 4 | 1047.951 | d4 | air |  |
| 5 | 3318.714 | 0.8 | 1.883 / 40.76 | element 3, asphere |
| 6 | 5.96 | 3.03 | air | asphere |
| 7 | -91.391 | 1.94 | 1.94595 / 17.98 | element 4 |
| 8 | -15.3 | 0.7 | 1.883 / 40.76 | element 5 |
| 9 | -44.573 | d9 | air | asphere |
| 10 | infinity | 0.1 | air | stop |
| 11 | 6.687 | 2.64 | 1.58913 / 61.14 | element 6, asphere |
| 12 | -13.045 | 0.1 | air | asphere |
| 13 | 5.392 | 1.95 | 1.603 / 65.44 | element 7 |
| 14 | 19.003 | 0.44 | 2.0033 / 28.27 | element 8 |
| 15 | 3.704 | d15 | air |  |
| 16 | 43.917 | 2.37 | 1.7433 / 49.33 | element 9, asphere |
| 17 | -16.386 | d17 | air | asphere |
| 18 | -9.213 | 0.98 | 1.84666 / 23.78 | element 10 |
| 19 | -9.266 | 0.69 | air |  |
| 20 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.85182E-04 | 9.57407E-06 | -1.36789E-07 | 7.34817E-10 |
| 6 | 0 | -2.91913E-04 | 3.07861E-06 | 1.0387E-07 | 1.07178E-08 |
| 9 | 0 | -2.76702E-04 | 3.13845E-06 | -2.86578E-07 | -1.69342E-11 |
| 11 | 0 | -6.83725E-04 | -2.81656E-05 | 9.31002E-07 | -1.90767E-07 |
| 12 | 0 | 3.17353E-05 | -2.97777E-05 | 3.13349E-07 | -1.12469E-07 |
| 16 | 0 | 1.04065E-04 | -1.28593E-05 | 5.59241E-08 | 2.19119E-11 |
| 17 | 0 | 3.28952E-04 | -3.14487E-05 | 8.22975E-07 | -1.11553E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.08 | mm | 0.0203 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 15.02 | mm | 0.0601 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 48.74 | mm | 0.195 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
