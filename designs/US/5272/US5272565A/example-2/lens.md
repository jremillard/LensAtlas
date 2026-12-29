# Zoom lens, 14 elements, 36 to 131 mm, f/4.6 to 5.84

- lens: US5272565A/example-2
- source: US5272565A
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 131
- f_number: 4.6 to 5.84
- half_field_deg: 31 to 9.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 14
elements and one aspheric surface. The focal length is 36 to 131 mm at f/4.6 to 5.84, with a half
field of 31 to 9.38 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d26 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 4.6 | 31 | 1.5 | 16.606 | 1 | 8.264101 |
| 2 | 69 | 5.2 | 17.41 | 9.716 | 7.738 | 12.995 | 8.264449 |
| 3 | 131 | 5.84 | 9.38 | 16.382 | 1 | 31.724 | 8.267552 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 456.8011 | 1.8 | 1.80518 / 25.43 | element 1 |
| 2 | 59.0618 | 5.4 | 1.6228 / 57.06 | element 2 |
| 3 | -85.2994 | 0.15 | air |  |
| 4 | 30.3327 | 3.2 | 1.48749 / 70.2 | element 3 |
| 5 | 51.3541 | d5 | air |  |
| 6 | -356.0846 | 1.38 | 1.7725 / 49.66 | element 4 |
| 7 | 30.1716 | 3.0047 | air |  |
| 8 | -53.1657 | 1 | 1.8061 / 40.95 | element 5 |
| 9 | 19.2104 | 4.1115 | 1.84666 / 23.88 | element 6 |
| 10 | -74.8936 | 1.1862 | air |  |
| 11 | -23.8078 | 1 | 1.79952 / 42.24 | element 7 |
| 12 | -41.4109 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 25.9046 | 4.3 | 1.60311 / 60.7 | element 8, asphere |
| 15 | -39.5483 | 0.15 | air |  |
| 16 | 31.9683 | 3.712 | 1.48749 / 70.2 | element 9 |
| 17 | -46.2491 | 0.5398 | air |  |
| 18 | -30.0094 | 1 | 1.84666 / 23.88 | element 10 |
| 19 | -327.066 | 1 | air |  |
| 20 | infinity | 21 | 1.51633 / 64.15 |  |
| 21 | infinity | 1 | air |  |
| 22 | 96.8252 | 9.9255 | 1.5927 / 35.29 | element 11 |
| 23 | -15.5755 | 1.1 | 1.8061 / 40.95 | element 12 |
| 24 | -61.6343 | 4.0168 | air |  |
| 25 | -14.4176 | 2.03 | 1.79952 / 42.24 | element 13 |
| 26 | -41.2565 | d26 | air |  |
| 27 | -120.3833 | 4.6222 | 1.48749 / 70.2 | element 14 |
| 28 | -42.7695 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | -4.3165E-06 | 1.4391E-08 | 8.6501E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 69 | mm | 0.276 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
