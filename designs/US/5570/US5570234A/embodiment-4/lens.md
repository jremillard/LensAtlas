# Zoom lens, 5 elements, 3.4 to 10 mm, f/2.8

- lens: US5570234A/embodiment-4
- source: US5570234A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.4 to 10
- f_number: 2.8
- half_field_deg: 33.5 to 12.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact wide-angle variable focal length
lens system". It has 5 elements and 3 aspheric surfaces. The focal length is 3.4 to 10 mm at f/2.8,
with a half field of 33.5 to 12.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d7 | d11 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.4 | 2.8 | 33.5 | 0.8 | 15.8184 | 5.2207 | 2.0878 | 0.992661 |
| 2 | 5.8 | 2.8 | not given | 9.5435 | 7.0749 | 3.9766 | 3.3319 | 0.992605 |
| 3 | 10 | 2.8 | 12.7 | 14.8684 | 1.75 | 1.75 | 5.5585 | 0.992506 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.1017 | 2.2 | 1.60311 / 60.7 | element 1 |
| 2 | -282.226 | d2 | air |  |
| 3 | 15.8672 | 0.8 | 1.7725 / 49.66 | element 2 |
| 4 | 4.3492 | 4.43 | air |  |
| 5 | -15.8348 | 2.47 | 1.80518 / 25.43 | element 3 |
| 6 | -14.0815 | d6 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | 4.6922 | 3.6 | 1.6779 / 55.33 | element 4, asphere |
| 9 | -8.1322 | 0.15 | air | asphere |
| 10 | 13.9633 | 0.7 | 1.84666 / 23.78 | element 5 |
| 11 | 3.7871 | d11 | air |  |
| 12 | infinity | 2.9 | 1.51633 / 64.15 |  |
| 13 | infinity | 1.6 | 1.617 / 62.79 |  |
| 14 | infinity | 1 | air |  |
| 15 | infinity | 0.75 | 1.51633 / 64.15 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -3.2937E-04 | -3.0442E-06 | -2.266E-07 | -2.1155E-09 | -2.248E-10 |
| 8 | 0 | -9.8685E-04 | -3.195E-05 | -1.7116E-06 | 8.3682E-07 | -3.2465E-08 |
| 9 | 0 | 2.9144E-03 | -1.0956E-04 | -8.7201E-07 | 1.9909E-06 | -4.501E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.4 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 5.8 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
