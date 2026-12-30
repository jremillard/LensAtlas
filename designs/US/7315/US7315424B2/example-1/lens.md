# Zoom lens, 10 elements, 5.95 to 45.93 mm, f/2.8 to 4.9

- lens: US7315424B2/example-1
- source: US7315424B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 5.95 to 45.93
- f_number: 2.8 to 4.9
- half_field_deg: 30.9 to 4.45
- wavelength_um: 0.436
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 10 elements and 2 aspheric surfaces. The focal length is 5.95 to 45.93 mm at f/2.8
to 4.9, with a half field of 30.9 to 4.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.436 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.95 | 2.8 | 30.9 | 0.4 | 18.17 | 7.02 | 2 | 0.992952 |
| 2 | 16.53 | not given | not given | 9.14 | 6.62 | 8.5 | 5.77 | 0.986692 |
| 3 | 45.93 | 4.9 | 4.45 | 16.02 | 1.99 | 19.45 | 2.4 | 0.985757 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.249 | 1 | 1.84666 / 23.9 | element 1 |
| 2 | 14.163 | 0.3 | air |  |
| 3 | 14.756 | 3.6 | 1.6968 / 55.5 | element 2 |
| 4 | 588.446 | d4 | air |  |
| 5 | 42.566 | 0.65 | 1.883 / 40.8 | element 3 |
| 6 | 6.411 | 3.21 | air |  |
| 7 | -16.8 | 0.6 | 1.6968 / 55.5 | element 4 |
| 8 | 36.609 | 0.6 | air |  |
| 9 | 16.196 | 1.8 | 1.92286 / 18.9 | element 5 |
| 10 | 104.247 | d10 | air |  |
| 11 | infinity | 0.7 | air | stop |
| 12 | 8.853 | 2.3 | 1.58313 / 59.4 | element 6, asphere |
| 13 | -17.423 | 0.2 | air | asphere |
| 14 | 4.563 | 1.9 | 1.48749 / 70.2 | element 7 |
| 15 | 13.129 | 0.5 | 1.63555 / 22.7 | element 8 |
| 16 | -106.19 | 0.7 | 1.80518 / 25.4 | element 9 |
| 17 | 3.601 | d17 | air |  |
| 18 | 8.977 | 2 | 1.48749 / 70.2 | element 10 |
| 19 | 116.182 | d19 | air |  |
| 20 | infinity | 1.3 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | -1.7174 | 1.64017E-04 | 8.0284E-07 | 1.88795E-08 |
| 13 | -0.165387 | 1.79023E-04 | -1.56975E-06 | 1.0472E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.95 | mm | 0.0238 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 16.53 | mm | 0.0661 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 45.93 | mm | 0.184 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
