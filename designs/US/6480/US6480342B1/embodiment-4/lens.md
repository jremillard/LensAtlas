# Zoom lens, 8 elements, 39.299 to 110.97 mm, f/4.76 to 10.9

- lens: US6480342B1/embodiment-4
- source: US6480342B1
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.299 to 110.97
- f_number: 4.76 to 10.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 39.299 to 110.97 mm at f/4.76 to 10.9. The table gives 3
positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 |
|---|---|---|---|---|---|
| 1 | 39.299 | 4.76 | not given | 12.78 | 9.2 |
| 2 | 69.988 | 7.6 | not given | 5.16 | 36.52 |
| 3 | 110.97 | 10.9 | not given | 1.55 | 73.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 700 | 1.35 | 1.65844 / 50.88 | element 1 |
| 2 | 43.387 | 0.1 | 1.5254 / 51.81 | element 2 |
| 3 | 60.867 | 3.97 | air | asphere |
| 4 | 58.251 | 1.7 | 1.6727 / 32.1 | element 3 |
| 5 | 18.388 | 8.44 | 1.56384 / 60.7 | element 4 |
| 6 | -14.685 | 1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -98.76 | 1.3 | 1.58313 / 59.38 | element 5 |
| 9 | 54.3 | 0.3 | 1.5254 / 51.81 | element 6 |
| 10 | 41.842 | 1.25 | air | asphere |
| 11 | 34.229 | 3.71 | 1.54814 / 45.79 | element 7 |
| 12 | -43.523 | 4.39 | air |  |
| 13 | -10.66 | 1.55 | 1.713 / 53.87 | element 8 |
| 14 | -46.608 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 15.062 | 9.25997E-05 | 4.55195E-07 | 1.20971E-08 | -2.91944E-10 | 4.48131E-12 |
| 10 | -12.626 | -4.7359E-05 | -2.14851E-07 | -1.10687E-08 | 1.684E-10 | -1.57352E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.299 | mm | 0.157 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 69.988 | mm | 0.28 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 110.97 | mm | 0.444 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
