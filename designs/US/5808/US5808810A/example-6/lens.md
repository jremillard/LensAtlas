# Zoom lens, 6 elements, 5.15 to 14.935 mm, f/2.87 to 4.87

- lens: US5808810A/example-6
- source: US5808810A
- example: Example 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 14.935
- f_number: 2.87 to 4.87
- half_field_deg: 31.45 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact rear focusing zoom lens system".
It has 6 elements and 4 aspheric surfaces. The focal length is 5.15 to 14.935 mm at f/2.87 to 4.87,
with a half field of 31.45 to 11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d7 | d13 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.87 | 31.45 | 2.4 | 7.69 | 8.132 | 1.2 | 4.27574 |
| 2 | 8.77 | 3.34 | 19.75 | 7.627 | 2.463 | 5.775 | 3.557 | 4.275785 |
| 3 | 14.935 | 4.87 | 11.9 | 8.89 | 1.2 | 1.2 | 8.132 | 4.274672 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.9641 | 2.4 | 1.48749 / 70.21 | element 1 |
| 2 | 130.1172 | d2 | air |  |
| 3 | -429.8425 | 0.8 | 1.60311 / 60.7 | element 2 |
| 4 | 3.7788 | 1.9 | air |  |
| 5 | 63.8413 | 2 | 1.80518 / 25.43 | element 3, asphere |
| 6 | -40.8753 | d6 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | 6.1854 | 3.9 | 1.58913 / 61.18 | element 4, asphere |
| 9 | -74.9799 | 0.15 | air |  |
| 10 | 22.5208 | 0.8 | 1.84666 / 23.78 | element 5 |
| 11 | 6.7746 | 1 | air |  |
| 12 | 15.5782 | 2.3 | 1.713 / 53.84 | element 6, asphere |
| 13 | -15.421 | d13 | air |  |
| 14 | infinity | 3.2222 | 1.51633 / 64.15 |  |
| 15 | infinity | 1.7778 | 1.617 / 62.79 |  |
| 16 | infinity | 1.1111 | air |  |
| 17 | infinity | 0.8333 | 1.51633 / 64.15 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 3.518E-05 | 4.8223E-05 | -2.4581E-06 | -8.5903E-08 | -2.7065E-09 |
| 6 | 0 | -8.3375E-04 | 2.4997E-05 | -5.3112E-06 | -1.652E-08 | -4.5693E-09 |
| 8 | 0 | -4.4694E-04 | 2.0103E-06 | -1.2654E-06 | 7.0664E-08 | -1.6197E-09 |
| 12 | 0 | -2.4111E-04 | -2.2362E-05 | 2.4E-06 | -1.4152E-07 | 2.4852E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 8.77 | mm | 0.0351 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 14.935 | mm | 0.0597 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
