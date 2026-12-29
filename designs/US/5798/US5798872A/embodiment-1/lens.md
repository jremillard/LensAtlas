# Zoom lens, 9 elements, 4.8 to 14.4 mm, f/2.8 to 4.36

- lens: US5798872A/embodiment-1
- source: US5798872A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 14.4
- f_number: 2.8 to 4.36
- half_field_deg: 35 to 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 4.8 to 14.4 mm at f/2.8 to 4.36, with a half field of 35 to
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

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 2.8 | 35 | 1.53999 | 11.66566 | 8.25015 | 1 |
| 2 | 8.31 | 3.13 | 20.7 | 8.31778 | 4.88786 | 5.81382 | 3.43633 |
| 3 | 14.4 | 4.36 | 12.2 | 11.20353 | 2.00212 | 1.5 | 7.75015 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.2217 | 3.2 | 1.48749 / 70.21 | element 1 |
| 2 | -404.5108 | d2 | air |  |
| 3 | 28.5136 | 1 | 1.7725 / 49.6 | element 2 |
| 4 | 5.627 | 3.9224 | air |  |
| 5 | -25.7015 | 1 | 1.48749 / 70.21 | element 3 |
| 6 | 11.1428 | 2.8 | 1.72825 / 28.46 | element 4 |
| 7 | 69.3916 | d7 | air | asphere |
| 8 | infinity | 1 | air | stop |
| 9 | 13.6604 | 2.1169 | 1.6968 / 55.53 | element 5 |
| 10 | 679.9383 | 1 | 1.56732 / 42.83 | element 6 |
| 11 | 12.3125 | d11 | air |  |
| 12 | 7.6136 | 3.285 | 1.713 / 53.84 | element 7, asphere |
| 13 | -113.6101 | 0.15 | air |  |
| 14 | 22.587 | 0.9866 | 1.84666 / 23.78 | element 8 |
| 15 | 7.0202 | 0.8546 | air |  |
| 16 | 23.7991 | 2.2 | 1.7725 / 49.6 | element 9 |
| 17 | -19.5845 | d17 | air |  |
| 18 | infinity | 4 | 1.51633 / 64.15 |  |
| 19 | infinity | 1 | air |  |
| 20 | infinity | 2.1 | 1.51633 / 64.15 |  |
| 21 | infinity | 4.22 | 1.617 / 62.8 |  |
| 22 | infinity | 1 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.15 |  |
| 24 | infinity | 1.1997 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -1.2573E-04 | -4.643E-06 | 7.2449E-08 |
| 12 | 0 | -3.0005E-04 | -3.9441E-07 | -6.4617E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 8.31 | mm | 0.0332 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 14.4 | mm | 0.0576 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
