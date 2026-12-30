# Zoom lens, 7 elements, 5.14 to 23.02 mm, f/2.31 to 5.35

- lens: US9122041B2/embodiment-2
- source: US9122041B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.14 to 23.02
- f_number: 2.31 to 5.35
- half_field_deg: 42.45 to 11.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and photographing apparatus
including the same". It has 7 elements and 4 aspheric surfaces. The focal length is 5.14 to 23.02 mm
at f/2.31 to 5.35, with a half field of 42.45 to 11.54 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.14 | 2.31 | 42.45 | 18.751 | 5.826 | 1 | 1.262966 |
| 2 | 23.02 | 5.35 | 11.54 | 1.913 | 27.121 | 0.000233642 | 6.540592 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.759 | 1.374 | 1.842 / 37 | element 1 |
| 2 | 7.253 | 2.256 | air |  |
| 3 | 18.664 | 1.506 | 2.099 / 16.8 | element 2, asphere |
| 4 | 49.953 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 7.598 | 2.943 | 1.849 / 40.6 | element 3, asphere |
| 7 | 222.874 | 0.189 | air | asphere |
| 8 | 8.593 | 1.653 | 1.827 / 38.9 | element 4 |
| 9 | -9.008 | 0.443 | 1.852 / 25.1 | element 5 |
| 10 | 4.606 | 0.794 | air |  |
| 11 | -85.465 | 0.929 | 1.743 / 23.7 | element 6 |
| 12 | -19.667 | d12 | air |  |
| 13 | 29.888 | 2.929 | 1.437 / 95.1 | element 7 |
| 14 | -15.103 | d14 | air |  |
| 15 | infinity | 0.3 | 1.517 / 64.1 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.5 | 1.517 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | -2.33642E-04 | -3.728988E-07 | 8.637718E-08 | 0 |
| 4 | -1 | -3.869736E-04 | 0 | 0 | 0 |
| 6 | -0.033128 | -1.26702E-04 | 3.553929E-06 | 7.936722E-08 | 4.259193E-09 |
| 7 | 2065.036257 | 1.70936E-04 | 4.598652E-06 | 3.698151E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 23.02 | mm | 0.0921 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
