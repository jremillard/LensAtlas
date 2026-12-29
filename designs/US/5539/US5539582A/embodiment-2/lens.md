# Zoom lens, 7 elements, 40 to 98 mm, f/4.1 to 10.1

- lens: US5539582A/embodiment-2
- source: US5539582A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40 to 98
- f_number: 4.1 to 10.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 5
aspheric surfaces. The focal length is 40 to 98 mm at f/4.1 to 10.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d5 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 40 | 4.1 | not given | 12.238 | 5.046 | 9.54 | 14.77116 |
| 2 | 60.6 | 6.4 | not given | 5.754 | 5.046 | 5.401 | 30.995604 |
| 3 | 98 | 10.1 | not given | 2.101 | 1.046 | 2.5 | 57.247216 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 214.4 | 1.449 | 1.72 / 50.31 | element 1 |
| 2 | 19.024 | 1.59 | air |  |
| 3 | 18.204 | 5.5 | 1.66446 / 35.84 | element 2 |
| 4 | 45.212 | d4 | air | asphere |
| 5 | infinity | d5 | air |  |
| 6 | 13.831 | 3.5 | 1.60311 / 60.74 | element 3, asphere |
| 7 | -5359.917 | 1.2 | air | asphere |
| 8 | -156.961 | 3 | 1.84666 / 23.82 | element 4 |
| 9 | 15.633 | 0.9 | air | asphere |
| 10 | 23.142 | 3.6 | 1.65446 / 33.86 | element 5 |
| 11 | -23.478 | 1 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -60.107 | 3.5 | 1.5834 / 30.23 | element 6, asphere |
| 14 | -18.746 | 2.902 | air |  |
| 15 | -11.433 | 1.56 | 1.713 / 53.93 | element 7 |
| 16 | 567.028 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 1.0373E-05 | 1.0681E-07 | -3.185E-09 | 4.591E-11 | -2.1619E-13 |
| 6 | 0 | -6.5323E-05 | -8.9345E-07 | -8.7765E-09 | 5.1935E-11 | -1.0888E-12 |
| 7 | 0 | -9.2872E-05 | -5.8409E-07 | -1.9615E-09 | 4.2039E-11 | 1.0855E-13 |
| 9 | 0 | 5.9177E-05 | -6.1332E-07 | -2.985E-09 | 1.9471E-11 | 6.2259E-13 |
| 13 | 0 | 5.1473E-05 | -4.2616E-07 | 1.2684E-08 | -4.2975E-11 | -3.1709E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 98 | mm | 0.392 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
