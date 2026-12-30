# Zoom lens, 6 elements, 7.793 to 22.406 mm, f/2.85 to 4.74

- lens: US7471459B2/example-13
- source: US7471459B2
- example: Example 13, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.793 to 22.406
- f_number: 2.85 to 4.74
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 6 elements and 3 aspheric surfaces. The focal length is 7.793 to 22.406 mm
at f/2.85 to 4.74. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 7.793 | 2.85 | not given | 15.6 | 3.96 | 6.15 |
| 2 | 13.201 | 3.55 | not given | 6.42 | 4.68 | 9.71 |
| 3 | 22.406 | 4.74 | not given | 1 | 7.13 | 15.76 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -120.395 | 1 | 1.8061 / 40.92 | element 1 |
| 2 | 7.653 | 1.6 | air | asphere |
| 3 | 10.272 | 1.6 | 1.92286 / 20.88 | element 2 |
| 4 | 19.021 | d4 | air |  |
| 5 | infinity | -0.6 | air | stop |
| 6 | 6.092 | 2.7 | 1.8061 / 40.92 | element 3, asphere |
| 7 | -8.957 | 0.5 | 1.6727 / 32.1 | element 4 |
| 8 | 3.826 | 2 | 1.497 / 81.54 | element 5 |
| 9 | 9.512 | d9 | air | asphere |
| 10 | 14.529 | 1.6 | 1.51633 / 64.14 | element 6 |
| 11 | 507.947 | d11 | air |  |
| 12 | infinity | 0.6 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.6 | air |  |
| 14 | infinity | 0.6 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.481 | 5.33432E-05 | 1.31789E-06 | -1.87256E-08 | -4.79094E-11 |
| 6 | -0.117 | -9.8724E-05 | -5.15054E-06 | 1.80533E-07 | -2.13356E-08 |
| 9 | -0.377 | 1.634E-03 | 3.9767E-05 | 2.09267E-06 | 1.70358E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.793 | mm | 0.0312 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 13.201 | mm | 0.0528 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 22.406 | mm | 0.0896 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
