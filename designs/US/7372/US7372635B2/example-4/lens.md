# Zoom lens, 10 elements, 6.818 to 19.653 mm, f/3.57 to 5.1

- lens: US7372635B2/example-4
- source: US7372635B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.818 to 19.653
- f_number: 3.57 to 5.1
- half_field_deg: 30.5 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Optical path bending type zoom lens system and
image taking apparatus including the same". It has 10 elements and 6 aspheric surfaces. The focal
length is 6.818 to 19.653 mm at f/3.57 to 5.1. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.818 | 3.57 | 30.5 | 0.6 | 5.66 | 7.47 | 2.5 | 2.75 |
| 2 | 11.526 | 4 | 18 | 3.47 | 2.8 | 4.74 | 5.29 | 2.69 |
| 3 | 19.653 | 5.1 | 10.9 | 5.48 | 0.8 | 0.8 | 9.19 | 2.71 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.601 | 0.8 | 1.92286 / 20.88 | element 1 |
| 2 | 10.274 | 1.71 | air |  |
| 3 | infinity | 7.4 | 1.801 / 34.9 |  |
| 4 | infinity | 0.16 | air |  |
| 5 | 16.442 | 2.74 | 1.7868 / 44.13 | element 2, asphere |
| 6 | -15.303 | d6 | air | asphere |
| 7 | -32.168 | 0.8 | 1.883 / 40.76 | element 3 |
| 8 | 20.848 | 0.7 | air |  |
| 9 | -22.286 | 0.7 | 1.883 / 40.76 | element 4 |
| 10 | 11.716 | 1.72 | 1.92286 / 20.88 | element 5 |
| 11 | -119.952 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 8.583 | 3.84 | 1.59635 / 59.32 | element 6, asphere |
| 14 | -14.212 | 0.15 | air | asphere |
| 15 | 8.45 | 3.92 | 1.497 / 81.54 | element 7 |
| 16 | -33.51 | 0.7 | 1.84666 / 23.78 | element 8 |
| 17 | 5.517 | 0.3 | air |  |
| 18 | 6.321 | 0.7 | 1.84666 / 23.78 | element 9 |
| 19 | 4.809 | d19 | air |  |
| 20 | 17.254 | 2.41 | 1.497 / 81.54 | element 10, asphere |
| 21 | -12.397 | d21 | air | asphere |
| 22 | infinity | 0.88 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.89 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -8.88876E-05 | -2.05062E-08 | -4.57479E-08 | -3.03644E-10 |
| 6 | 0 | 2.05704E-06 | 7.72185E-09 | -1.95829E-08 | -8.0847E-10 |
| 13 | 0 | -2.57739E-04 | -3.58372E-06 | 2.27081E-07 | -1.65528E-08 |
| 14 | 0 | 1.53919E-04 | 3.18624E-06 | -2.93908E-07 | -3.53209E-09 |
| 20 | 0 | 5.82785E-04 | -2.69526E-05 | 3.96147E-07 | -5.0716E-08 |
| 21 | 0 | 4.65781E-04 | -1.31534E-06 | -1.58552E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.818 | mm | 0.0273 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 11.526 | mm | 0.0461 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 19.653 | mm | 0.0786 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
