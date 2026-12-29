# Zoom lens, 8 elements, 10.3 to 26.19 mm, f/2.06 to 3.3

- lens: US5260834A/example-6
- source: US5260834A
- example: Example 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 26.19
- f_number: 2.06 to 3.3
- half_field_deg: 22.2 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Small zoom lens system". It has 8 elements
and 2 aspheric surfaces. The focal length is 10.3 to 26.19 mm at f/2.06 to 3.3, with a half field of
22.2 to 9.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d16 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 2.06 | 22.2 | 1 | 6.325 | 6.577 | 8.136 | 1.290067 |
| 2 | 16.42 | 2.37 | 14.3 | 4.146 | 3.179 | 4.616 | 10.097 | 1.29 |
| 3 | 26.19 | 3.3 | 9.1 | 6.325 | 1 | 1.8 | 12.913 | 1.289802 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.3245 | 1.1 | 1.84666 / 23.78 | element 1 |
| 2 | 11.8868 | 0.42 | air |  |
| 3 | 15.0103 | 3.2 | 1.6968 / 55.52 | element 2 |
| 4 | -44.9603 | d4 | air |  |
| 5 | -37.4832 | 0.9 | 1.801 / 34.97 | element 3 |
| 6 | 9.1832 | 1.47 | air |  |
| 7 | -9.4743 | 0.8 | 1.58267 / 46.33 | element 4 |
| 8 | 10.995 | 2 | 1.84666 / 23.78 | element 5 |
| 9 | -35.9264 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 7.6006 | 5 | 1.58913 / 61.18 | element 6, asphere |
| 12 | -19.0955 | 0.15 | air |  |
| 13 | 13.1572 | 0.8 | 1.84666 / 23.78 | element 7 |
| 14 | 6.2559 | 1.64 | air |  |
| 15 | 30.5774 | 2.9 | 1.60311 / 60.7 | element 8 |
| 16 | -25.8351 | d16 | air | asphere |
| 17 | infinity | 1.6 | 1.51633 / 64.15 |  |
| 18 | infinity | 4.4 | 1.54771 / 62.83 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -4.453E-04 | -1.1465E-06 | -9.79E-08 |
| 16 | 0 | -9.4684E-05 | 6.9271E-06 | -5.5011E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 16.42 | mm | 0.0657 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 26.19 | mm | 0.105 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
