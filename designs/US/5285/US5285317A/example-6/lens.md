# Zoom lens, 11 elements, 6.69 to 50.55 mm, f/1.72 to 2.45

- lens: US5285317A/example-6
- source: US5285317A
- example: Example 6, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.69 to 50.55
- f_number: 1.72 to 2.45
- half_field_deg: 25.21 to 3.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements and
one aspheric surface. The focal length is 6.69 to 50.55 mm at f/1.72 to 2.45, with a half field of
25.21 to 3.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.69 | 1.72 | 25.21 | 1 | 13.668 | 3.364 | 1.102 | 0.093477 |
| 2 | 18.4 | 2.13 | 9.71 | 8.238 | 6.429 | 8.092 | 3.612 | 0.099083 |
| 3 | 50.55 | 2.45 | 3.57 | 13.668 | 1 | 14.726 | 2.408 | 0.078135 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.2217 | 1 | 1.78472 / 25.71 | element 1 |
| 2 | 24.51 | 5.7 | 1.60311 / 60.7 | element 2 |
| 3 | -48.5222 | 0.15 | air |  |
| 4 | 18.7173 | 3.4 | 1.6223 / 53.2 | element 3 |
| 5 | 42.8639 | d5 | air |  |
| 6 | 92.6601 | 0.8423 | 1.60311 / 60.7 | element 4 |
| 7 | 6.7565 | 2.5 | air |  |
| 8 | -7.3626 | 0.8 | 1.60311 / 60.7 | element 5 |
| 9 | 10.2105 | 2.5 | 1.84666 / 23.88 | element 6 |
| 10 | 95.7738 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 16.7262 | 3.3 | 1.60311 / 60.7 | element 7, asphere |
| 13 | -20.0243 | 0.411 | air |  |
| 14 | 9.1322 | 3.583 | 1.60311 / 60.7 | element 8 |
| 15 | -63.343 | 0.4364 | air |  |
| 16 | 44.2932 | 1 | 1.78472 / 25.71 | element 9 |
| 17 | 6.2434 | d17 | air |  |
| 18 | 9.4023 | 1 | 1.60342 / 38.01 | element 10 |
| 19 | 6.1828 | 0.5 | air |  |
| 20 | 6.8117 | 4.4 | 1.5163 / 64.15 | element 11 |
| 21 | -38.3674 | d21 | air |  |
| 22 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 23 | infinity | 1.21 | air |  |
| 24 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -1.7924E-04 | 4.4485E-07 | -2.2201E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.69 | mm | 0.0268 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 18.4 | mm | 0.0736 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 50.55 | mm | 0.202 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
