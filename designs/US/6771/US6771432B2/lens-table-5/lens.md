# Zoom lens, 8 elements, 6.027 to 17.996 mm, f/2.62 to 4.04

- lens: US6771432B2/lens-table-5
- source: US6771432B2
- example: Lens table 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.027 to 17.996
- f_number: 2.62 to 4.04
- half_field_deg: 32.3 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 8 elements and 4 aspheric surfaces. The focal length is 6.027 to 17.996 mm at
f/2.62 to 4.04, with a half field of 32.3 to 11 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d9 | d10 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.02709 | 2.6193 | 32.3 | 0.80042 | 13.67313 | 7.94928 | 1.69392 | 3.50041 |
| 2 | 10.40552 | 3.3129 | 18.9 | 6.82411 | 7.63416 | 4.1863 | 6.18157 | 2.76626 |
| 3 | 17.99646 | 4.0433 | 11 | 13.07966 | 1.39413 | 1.19879 | 10.4493 | 1.49565 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.5126 | 1 | 1.7847 / 26.29 | element 1 |
| 2 | 9.9406 | 2.8 | air | asphere |
| 3 | infinity | 12 | 1.8061 / 40.92 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 33.853 | 3.1 | 1.7725 / 49.6 | element 2 |
| 6 | -21.7247 | d6 | air |  |
| 7 | -22.9665 | 0.9 | 1.7725 / 49.6 | element 3 |
| 8 | 7.9115 | 2.5 | 1.71736 / 29.52 | element 4 |
| 9 | 55.6404 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 8.1626 | 2.2 | 1.7432 / 49.34 | element 5, asphere |
| 12 | -278.0091 | 0.15 | air | asphere |
| 13 | 7.0366 | 2.5 | 1.60311 / 60.64 | element 6 |
| 14 | 50 | 0.7 | 1.84666 / 23.78 | element 7 |
| 15 | 4.2115 | d15 | air |  |
| 16 | 6.7994 | 2 | 1.58313 / 59.38 | element 8, asphere |
| 17 | 13.6965 | d17 | air |  |
| 18 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.8 | air |  |
| 20 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 21 | infinity | 1.3586 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -4.8339E-05 | 1.9771E-07 | -1.3364E-08 |
| 11 | 0 | -2.9041E-04 | 2.3089E-05 | -1.0828E-06 |
| 12 | 0 | -1.9946E-04 | 3.1348E-05 | -1.4447E-06 |
| 16 | 0 | -2.4256E-04 | -6.3914E-06 | 1.6763E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.02709 | mm | 0.0241 | printed | lens table of Lens table 5 in text.md |
| f_2 | focal length | position 2 | 10.40552 | mm | 0.0416 | printed | lens table of Lens table 5 in text.md |
| f_3 | focal length | position 3 | 17.99646 | mm | 0.072 | printed | lens table of Lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
