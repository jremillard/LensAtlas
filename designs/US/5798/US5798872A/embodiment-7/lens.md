# Zoom lens, 8 elements, 4.8 to 14.4 mm, f/2.8 to 4.24

- lens: US5798872A/embodiment-7
- source: US5798872A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 14.4
- f_number: 2.8 to 4.24
- half_field_deg: 35.1 to 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 4.8 to 14.4 mm at f/2.8 to 4.24, with a half field of 35.1 to
12.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d10 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 2.8 | 35.1 | 1.53667 | 12.68226 | 8.40777 | 1 |
| 2 | 8.31 | 3.14 | 20.6 | 8.81405 | 5.40488 | 5.86593 | 3.54184 |
| 3 | 14.4 | 4.24 | 12.2 | 12.21681 | 2.00212 | 1.5 | 7.90777 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.9375 | 2.8 | 1.60311 / 60.7 | element 1 |
| 2 | -185.1334 | d2 | air |  |
| 3 | 30.6812 | 1 | 1.7725 / 49.6 | element 2 |
| 4 | 6.8533 | 4.3009 | air |  |
| 5 | -16.1611 | 1 | 1.48749 / 70.21 | element 3 |
| 6 | 13.6857 | 2.4 | 1.80518 / 25.43 | element 4 |
| 7 | 57.5052 | d7 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | -51.9348 | 1.5 | 1.51633 / 64.15 | element 5 |
| 10 | -26.5762 | d10 | air | asphere |
| 11 | 6.871 | 3.7666 | 1.6779 / 55.33 | element 6, asphere |
| 12 | 452.4983 | 0.1545 | air |  |
| 13 | 23.8871 | 1 | 1.84666 / 23.78 | element 7 |
| 14 | 6.4093 | 0.9156 | air |  |
| 15 | 24.5394 | 2.2 | 1.71999 / 50.25 | element 8 |
| 16 | -15.2331 | d16 | air |  |
| 17 | infinity | 4 | 1.51633 / 64.15 |  |
| 18 | infinity | 1 | air |  |
| 19 | infinity | 2.1 | 1.51633 / 64.15 |  |
| 20 | infinity | 4.22 | 1.617 / 62.8 |  |
| 21 | infinity | 1 | air |  |
| 22 | infinity | 0.8 | 1.51633 / 64.15 |  |
| 23 | infinity | 1.1967 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -1.1669E-04 | 4.3658E-06 | -1.5811E-07 |
| 11 | 0 | -3.5478E-04 | -6.411E-07 | -1.2009E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 8.31 | mm | 0.0332 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 14.4 | mm | 0.0576 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
