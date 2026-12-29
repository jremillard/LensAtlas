# Zoom lens, 8 elements, 10.3 to 26.19 mm, f/2.06 to 3.3

- lens: US5260834A/example-7
- source: US5260834A
- example: Example 7, in text.md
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
and 3 aspheric surfaces. The focal length is 10.3 to 26.19 mm at f/2.06 to 3.3, with a half field of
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

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d16 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 2.06 | 22.2 | 1 | 6.38 | 6.653 | 6.822 | 1.29686 |
| 2 | 16.42 | 2.37 | 14.3 | 4.199 | 3.18 | 4.684 | 8.792 | 1.296659 |
| 3 | 26.19 | 3.3 | 9.1 | 6.38 | 1 | 1.8 | 11.675 | 1.296849 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.5774 | 1.1 | 1.84666 / 23.78 | element 1 |
| 2 | 12.1065 | 0.37 | air |  |
| 3 | 14.9556 | 3.2 | 1.6968 / 55.52 | element 2 |
| 4 | -49.1453 | d4 | air |  |
| 5 | -38.5589 | 0.9 | 1.801 / 34.97 | element 3 |
| 6 | 9.0436 | 1.5 | air |  |
| 7 | -9.5917 | 0.8 | 1.58267 / 46.33 | element 4 |
| 8 | 10.9495 | 2 | 1.84666 / 23.78 | element 5 |
| 9 | -34.9714 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 7.7536 | 5 | 1.58913 / 61.18 | element 6, asphere |
| 12 | -18.4124 | 0.15 | air |  |
| 13 | 13.1789 | 0.8 | 1.84666 / 23.78 | element 7 |
| 14 | 6.2235 | 1.7 | air |  |
| 15 | 29.478 | 2.9 | 1.60311 / 60.7 | element 8 |
| 16 | -25.6509 | d16 | air | asphere |
| 17 | infinity | 1 | 1.49216 / 57.5 | asphere |
| 18 | infinity | 0.7811 | air |  |
| 19 | infinity | 1.6 | 1.51633 / 64.15 |  |
| 20 | infinity | 4.4 | 1.54771 / 62.83 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -4.3326E-04 | -1.8092E-06 | -7.5075E-08 |
| 16 | 0 | -1.3721E-04 | 6.8246E-06 | -6.0434E-07 |
| 17 | 0 | -1.1475E-04 | 1.0479E-05 | -3.9435E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 16.42 | mm | 0.0657 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 26.19 | mm | 0.105 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
