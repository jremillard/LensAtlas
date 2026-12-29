# Zoom lens, 8 elements, 4.8 to 16.8 mm, f/2.8 to 4.88

- lens: US5798872A/embodiment-3
- source: US5798872A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 16.8
- f_number: 2.8 to 4.88
- half_field_deg: 34.7 to 10.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 4.8 to 16.8 mm at f/2.8 to 4.88, with a half field of 34.7 to
10.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 2.8 | 34.7 | 1.56985 | 11.96776 | 9.36708 | 1 |
| 2 | 8.98 | 3.17 | 18.3 | 9.09074 | 4.44687 | 6.84144 | 3.52565 |
| 3 | 16.8 | 4.88 | 10.4 | 11.53549 | 2.00212 | 1.5 | 8.86708 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.6646 | 1 | 1.80518 / 25.43 | element 1 |
| 2 | 21.7287 | 1 | air |  |
| 3 | 35.2428 | 4 | 1.51633 / 64.15 | element 2 |
| 4 | -57.7414 | d4 | air |  |
| 5 | -127.544 | 1 | 1.7725 / 49.6 | element 3 |
| 6 | 4.9939 | 2.5618 | air |  |
| 7 | 22.841 | 2.3 | 1.84666 / 23.78 | element 4 |
| 8 | 266.9477 | d8 | air | asphere |
| 9 | infinity | 1 | air | stop |
| 10 | 8.9364 | 1.3 | 1.51633 / 64.15 | element 5 |
| 11 | 8.7258 | d11 | air |  |
| 12 | 7.4998 | 3.8883 | 1.6779 / 55.33 | element 6, asphere |
| 13 | -72.9268 | 0.2756 | air |  |
| 14 | 22.2557 | 1 | 1.84666 / 23.78 | element 7 |
| 15 | 6.7138 | 0.8471 | air |  |
| 16 | 20.129 | 2.2 | 1.7725 / 49.6 | element 8 |
| 17 | -19.126 | d17 | air |  |
| 18 | infinity | 4 | 1.51633 / 64.15 |  |
| 19 | infinity | 1 | air |  |
| 20 | infinity | 2.1 | 1.51633 / 64.15 |  |
| 21 | infinity | 4.22 | 1.617 / 62.8 |  |
| 22 | infinity | 1 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.15 |  |
| 24 | infinity | 1.1996 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -3.2539E-04 | -1.2741E-05 | -1.7372E-07 |
| 12 | 0 | -3.0986E-04 | -4.4168E-07 | -7.4818E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 8.98 | mm | 0.0359 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 16.8 | mm | 0.0672 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
