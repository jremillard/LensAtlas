# Zoom lens, 12 elements, 72.4 to 48.3 mm, f/2.97 to 2.5

- lens: US5914820A/embodiment-11
- source: US5914820A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.4 to 48.3
- f_number: 2.97 to 2.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 12 elements and one
aspheric surface. The focal length is 72.4 to 48.3 mm at f/2.97 to 2.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 72.4 | 2.97 | not given | 3 | 24.411 | 20 | 9.906814 |
| 2 | 59 | 2.67 | not given | 20.745 | 12.18 | 26 | 9.906524 |
| 3 | 48.3 | 2.5 | not given | 42.387 | 2.5 | 32 | 9.90617 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 490.314 | 3 | 1.62041 / 60.29 | element 1 |
| 2 | 52.502 | 8 | air |  |
| 3 | 123.723 | 2.5 | 1.62041 / 60.29 | element 2 |
| 4 | 46.378 | 4 | air |  |
| 5 | 69.6 | 8 | 1.5834 / 30.23 | element 3 |
| 6 | -8645.285 | d6 | air | asphere |
| 7 | 55.285 | 5 | 1.62041 / 60.29 | element 4 |
| 8 | 630.716 | 3 | air |  |
| 9 | 77.736 | 3 | 1.80518 / 25.43 | element 5 |
| 10 | 35.712 | 2 | air |  |
| 11 | 40.82 | 5 | 1.62041 / 60.29 | element 6 |
| 12 | -200.843 | d12 | air |  |
| 13 | 56.681 | 6 | 1.80518 / 25.43 | element 7 |
| 14 | 90.76 | 5 | air |  |
| 15 | -767.483 | 3 | 1.7856 / 42.81 | element 8 |
| 16 | 49.998 | d16 | air |  |
| 17 | -209.96 | 2.5 | 1.80518 / 25.43 | element 9 |
| 18 | 130.313 | 4 | air |  |
| 19 | -5033.979 | 8 | 1.62041 / 60.29 | element 10 |
| 20 | -55.834 | 0.1 | air |  |
| 21 | 116.193 | 7 | 1.62041 / 60.29 | element 11 |
| 22 | -522.272 | 0.1 | air |  |
| 23 | 54.492 | 7 | 1.62041 / 60.29 | element 12 |
| 24 | 120.748 | 5 | air |  |
| 25 | infinity | 40 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -1.1771E-06 | -1.5279E-11 | -5.7687E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.4 | mm | 0.29 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 59 | mm | 0.236 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 48.3 | mm | 0.193 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
