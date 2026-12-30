# Zoom lens, 10 elements, 3.99 to 77.7 mm, f/1.74 to 3.35

- lens: US6710932B2/embodiment-2
- source: US6710932B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 3.99 to 77.7
- f_number: 1.74 to 3.35
- half_field_deg: 6.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system with
temperature compensation function and video camera using the same". It has 10 elements and one
aspheric surface. The focal length is 3.99 to 77.7 mm at f/1.74 to 3.35, with a half field of 6.68
degrees. The table gives 2 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.99 | 1.74 | 6.68 | 0.641 | 25.891 | 11.335 | 4 | 4.242622 |
| 2 | 77.7 | 3.35 | not given | 25.543 | 0.988 | 12.623 | 2.712 | 4.24705 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.923 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 28.108 | 4.75 | 1.60311 / 60.6 | element 2 |
| 3 | -149.873 | 0.12 | air |  |
| 4 | 24.418 | 2.85 | 1.62041 / 60.4 | element 3 |
| 5 | 64.511 | d5 | air |  |
| 6 | 37.66 | 0.55 | 1.834 / 37.3 | element 4 |
| 7 | 7.181 | 2.925 | air |  |
| 8 | -9.001 | 0.55 | 1.72 / 50.5 | element 5 |
| 9 | 8.908 | 2.55 | 1.84666 / 23.8 | element 6 |
| 10 | -102.083 | d10 | air |  |
| 11 | infinity | 0.75 | air | stop |
| 12 | 10.681 | 3.2 | 1.49176 / 57.6 | element 7, asphere |
| 13 | 52.009 | d13 | air |  |
| 14 | 12.332 | 0.55 | 1.84666 / 23.8 | element 8 |
| 15 | 6.405 | 3.25 | 1.713 / 54.1 | element 9 |
| 16 | -47.893 | 1.1 | air |  |
| 17 | -32.965 | 1.65 | 1.49176 / 57.6 | element 10 |
| 18 | -43.56 | d18 | air |  |
| 19 | infinity | 2.9 | 1.51633 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 |
|---|---|---|---|---|---|
| 12 | -1.2786 | -9.47288E-05 | 7.40295E-08 | -7.294E-10 | -2.93142E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.99 | mm | 0.016 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 77.7 | mm | 0.311 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
