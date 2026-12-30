# Zoom lens, 21 elements, 18.4 to 264.21 mm, f/3.5 to 6.32

- lens: US8238038B2/lens-table-1
- source: US8238038B2
- example: Lens table 1, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.4 to 264.21
- f_number: 3.5 to 6.32
- half_field_deg: 38.25 to 3.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "High variable power zoom lens". It has 21 elements
and 3 aspheric surfaces. The focal length is 18.4 to 264.21 mm at f/3.5 to 6.32, with a half field
of 38.25 to 3.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d27 | d35 |
|---|---|---|---|---|---|---|---|
| 1 | 18.4 | 3.5 | 38.25 | 2.058 | 30.539 | 7.717 | 38.685126 |
| 2 | 71.1 | 5.24 | 11.55 | 39.047 | 11.868 | 3.529 | 75.561807 |
| 3 | 264.21 | 6.32 | 3.15 | 68.462 | 1.055 | 2.329 | 97.162977 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.3524 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 66.4807 | 8 | 1.497 / 81.61 | element 2 |
| 3 | -1326.8193 | 0.2 | air |  |
| 4 | 72.3127 | 4.5 | 1.618 / 63.39 | element 3 |
| 5 | 180.4067 | d5 | air |  |
| 6 | 90.3327 | 0.2 | 1.5146 / 49.96 | element 4, asphere |
| 7 | 83.8997 | 1.2 | 1.804 / 46.58 | element 5 |
| 8 | 14.845 | 6.4 | air |  |
| 9 | -34.8049 | 1 | 1.804 / 46.58 | element 6 |
| 10 | 47.2288 | 0.8 | air |  |
| 11 | 34.7194 | 4.8 | 1.84666 / 23.78 | element 7 |
| 12 | -33.6597 | 1.2 | air |  |
| 13 | -25.046 | 1 | 1.883 / 40.78 | element 8 |
| 14 | -207.5416 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 37.3663 | 1 | 1.84666 / 23.78 | element 9 |
| 17 | 26.4946 | 4 | 1.48749 / 70.21 | element 10 |
| 18 | -1075.5953 | 0.2 | air |  |
| 19 | 32.6392 | 3.2918 | 1.48749 / 70.21 | element 11 |
| 20 | -111.6338 | 0.2 | air |  |
| 21 | 25.7859 | 4.144 | 1.497 / 81.61 | element 12 |
| 22 | 3099.5581 | 1 | 1.834 / 37.17 | element 13 |
| 23 | 76.3793 | 2.7717 | air |  |
| 24 | -56.3646 | 0.2 | 1.5361 / 41.2 | element 14, asphere |
| 25 | -56.3646 | 1 | 1.7725 / 49.6 | element 15 |
| 26 | 33.9463 | 2.2 | 1.8081 / 22.8 | element 16 |
| 27 | 68.76 | d27 | air |  |
| 28 | 46.2651 | 0.2 | 1.5146 / 49.96 | element 17, asphere |
| 29 | 46.2651 | 4 | 1.48749 / 70.21 | element 18 |
| 30 | -30.1602 | 0.2 | air |  |
| 31 | 146.4471 | 4 | 1.48749 / 70.21 | element 19 |
| 32 | -31.1609 | 1 | 1.804 / 46.58 | element 20 |
| 33 | 50.4511 | 1.2 | air |  |
| 34 | 92.7722 | 4 | 1.48749 / 70.21 | element 21 |
| 35 | -43.2518 | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 7.56725E-06 | -7.65747E-09 | -2.26456E-11 | 1.23747E-13 |
| 24 | 0 | 7.89296E-06 | 9.60742E-09 | 3.69345E-11 | -7.34306E-13 |
| 28 | 0 | -3.19107E-05 | -5.55382E-09 | -3.27936E-11 | 3.69412E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.4 | mm | 0.0736 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 71.1 | mm | 0.284 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 264.21 | mm | 1.06 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
