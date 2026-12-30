# Zoom lens, 8 elements, 6.53 to 31.35 mm, f/1.84 to 2.54

- lens: US7990438B2/example-3
- source: US7990438B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.53 to 31.35
- f_number: 1.84 to 2.54
- half_field_deg: 34.685 to 6.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Imaging apparatus adapted to implement
electrical image restoration processing". It has 8 elements and 8 aspheric surfaces. The focal
length is 6.53 to 31.35 mm at f/1.84 to 2.54. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.53 | 1.84 | 34.685 | 0.95 | 18.14 | 3.4 | 3.86 |
| 2 | 14.3 | 2.16 | 14.97 | 6.21 | 7.29 | 4.17 | 5.8 |
| 3 | 31.35 | 2.54 | 6.83 | 11.54 | 1.35 | 10.53 | 2.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 325.405 | 1 | 2.00069 / 25.46 | element 1 |
| 2 | 27.199 | 0.1 | air |  |
| 3 | 15.067 | 4.27 | 1.77377 / 47.17 | element 2, asphere |
| 4 | -38.403 | d4 | air | asphere |
| 5 | -16.42 | 0.8 | 1.8061 / 40.92 | element 3, asphere |
| 6 | 7.005 | 3.04 | air | asphere |
| 7 | 20.739 | 1.78 | 1.94595 / 17.98 | element 4 |
| 8 | 160.814 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 6.981 | 3.81 | 1.58913 / 61.14 | element 5, asphere |
| 11 | -36.565 | 0.1 | air | asphere |
| 12 | 7.062 | 2.72 | 1.8061 / 40.92 | element 6, asphere |
| 13 | -57.657 | 0.52 | 2.00069 / 25.46 | element 7 |
| 14 | 4.263 | d14 | air |  |
| 15 | 11.54 | 2.3 | 1.7433 / 49.33 | element 8, asphere |
| 16 | 62.647 | d16 | air |  |
| 17 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.6 | air |  |
| 19 | infinity | 0.6 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.413 | -1.62992E-05 | -1.56441E-07 | 2.1101E-09 | -8.78346E-12 |
| 4 | -9.142 | -5.96973E-07 | -4.80555E-08 | 1.47942E-09 | -6.75206E-12 |
| 5 | -0.72 | 2.01103E-05 | 3.69048E-06 | -5.35288E-08 | 2.68214E-10 |
| 6 | -0.713 | -2.86652E-04 | 3.67021E-06 | 6.89531E-08 | -1.37487E-09 |
| 10 | 0.199 | -2.13259E-04 | -3.81513E-06 | 2.31037E-09 | -1.84701E-09 |
| 11 | 0 | 2.99129E-05 | 1.41415E-05 | -6.42403E-07 | 1.38786E-08 |
| 12 | 0 | -2.4061E-04 | 3.55181E-06 | -2.99979E-07 | -1.20631E-08 |
| 15 | 0 | -3.62021E-05 | 4.44206E-06 | -7.43421E-08 | 2.82397E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.53 | mm | 0.0261 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 14.3 | mm | 0.0572 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 31.35 | mm | 0.125 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
