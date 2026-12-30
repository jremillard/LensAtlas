# Zoom lens, 10 elements, 4.380 to 41.172 mm, f/3.240 to 5.897

- lens: US8369023B2/embodiment-1
- source: US8369023B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.380 to 41.172
- f_number: 3.240 to 5.897
- half_field_deg: 41.682 to 5.411
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Lens system and image capturing device
having the same". It has 10 elements and 6 aspheric surfaces. The focal length is 4.380 to 41.172 mm
at f/3.240 to 5.897, with a half field of 41.682 to 5.411 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.380 | 3.240 | 41.682 | 0.575 | 13.831 | 4.313 | 3.104 |
| 2 | 13.140 | 4.835 | 16.531 | 8.572 | 5.768 | 10.455 | 3.000 |
| 3 | 41.172 | 5.897 | 5.411 | 18.756 | 1.100 | 14.633 | 2.100 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.404 | 0.93 | 1.931644 / 22.2224 | element 1 |
| 2 | 17.14 | 2.71 | 1.497436 / 81.4906 | element 2 |
| 3 | 56.074 | 0.1 | air |  |
| 4 | 26.611 | 1.88 | 1.822682 / 45.0985 | element 3 |
| 5 | 91 | d5 | air |  |
| 6 | 86.195 | 0.6 | 1.872825 / 41.4325 | element 4 |
| 7 | 5.994 | 2.66 | air |  |
| 8 | -80.217 | 0.66 | 1.798889 / 47.2668 | element 5, asphere |
| 9 | 8.536 | 0.28 | air | asphere |
| 10 | 9.735 | 1.19 | 1.92286 / 20.8804 | element 6 |
| 11 | 99 | d11 | air |  |
| 12 | infinity | 0.3 | air |  |
| 13 | 4.643 | 1.53 | 1.579828 / 66.1344 | element 7, asphere, stop |
| 14 | -14.681 | 0.1 | air | asphere |
| 15 | 5.628 | 1.14 | 1.651599 / 58.4039 | element 8 |
| 16 | 8.856 | 0.45 | 1.856256 / 25.9977 | element 9 |
| 17 | 3.206 | d17 | air |  |
| 18 | 35.037 | 1.67 | 1.496997 / 81.6084 | element 10, asphere |
| 19 | -12.728 | d19 | air | asphere |
| 20 | infinity | 0.3 | 1.516798 / 64.1983 |  |
| 21 | infinity | 0.3 | air |  |
| 22 | infinity | 0.5 | 1.516798 / 64.1983 |  |
| 23 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -38.08605 | -1.933574E-03 | 1.102705E-04 | -2.367617E-06 | 1.321229E-08 |
| 9 | -6.11824 | -8.93066E-04 | 1.00616E-04 | -2.016335E-06 | 0 |
| 13 | -0.92295 | 2.541269E-04 | -1.302114E-05 | 1.165031E-05 | -1.736424E-07 |
| 14 | -9.34473 | 5.361785E-04 | -1.219555E-05 | 1.15517E-05 | 0 |
| 18 | 0.49483 | 2.748435E-04 | 0 | 0 | 0 |
| 19 | -0.99753 | 5.341231E-04 | -1.101354E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.380 | mm | 0.0175 | printed | embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4 | mm | 0.0299 | printed | embodiment 1 in text.md |
| f_2 | focal length | position 2 | 13.140 | mm | 0.0526 | printed | embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4 | mm | 0.0315 | printed | embodiment 1 in text.md |
| f_3 | focal length | position 3 | 41.172 | mm | 0.165 | printed | embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4 | mm | 0.0459 | printed | embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names a second state, "single focus", in which other lenses stand in place of surfaces
  13 to 16. It is not in this file.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
