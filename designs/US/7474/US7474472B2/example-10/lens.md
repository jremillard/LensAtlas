# Zoom lens, 7 elements, 7.87 to 22.67 mm, f/1.86 to 2.93

- lens: US7474472B2/example-10
- source: US7474472B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.87 to 22.67
- f_number: 1.86 to 2.93
- half_field_deg: 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens, and imaging system comprising the
same". It has 7 elements and 7 aspheric surfaces. The focal length is 7.87 to 22.67 mm at f/1.86 to
2.93, with a half field of 6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 7.87 | 1.86 | 6 | 19.5 | 5.74 | 2.05 | 0.48 |
| 2 | 12.54 | 2.14 | not given | 8.63 | 6.07 | 4.8 | 0.41 |
| 3 | 22.67 | 2.93 | not given | 1.9 | 14.93 | 8.03 | 0.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.206 | 0.9 | 1.6935 / 53.21 | element 1, asphere |
| 2 | 11.291 | 1.8 | 1.84666 / 23.78 | element 2 |
| 3 | 17.553 | d3 | air | asphere |
| 4 | infinity | 0.1 | air | stop |
| 5 | 9.783 | 2.26 | 1.7432 / 49.34 | element 3, asphere |
| 6 | -107.62 | 0.1 | air | asphere |
| 7 | 6.333 | 2 | 1.72916 / 54.68 | element 4 |
| 8 | 9.228 | 0.6 | 2.0017 / 20.64 | element 5 |
| 9 | 4.744 | d9 | air |  |
| 10 | 14.018 | 2.72 | 1.6935 / 53.21 | element 6, asphere |
| 11 | 260.132 | d11 | air | asphere |
| 12 | 130.344 | 1 | 1.52542 / 55.78 | element 7, asphere |
| 13 | infinity | d13 | air |  |
| 14 | infinity | 0.74 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.263 | 1.90374E-06 | -3.84263E-07 | 8.63693E-09 | 6.67354E-12 | -1.53332E-12 | 1.13376E-14 |
| 3 | -0.263 | -2.63248E-05 | 2.90936E-07 | -1.20811E-08 | 1.8537E-10 | 0 | 0 |
| 5 | -0.263 | -5.86359E-05 | 2.39004E-07 | 2.34845E-08 | 5.34915E-10 | 0 | 0 |
| 6 | -234.189 | 2.88968E-05 | 1.01712E-06 | 9.63087E-09 | 7.6455E-10 | 0 | 0 |
| 10 | -6.835 | 1.00639E-06 | -4.88584E-06 | 0 | 0 | 0 | 0 |
| 11 | 0 | -4.99152E-04 | -9.09044E-07 | 0 | 0 | 0 | 0 |
| 12 | 0 | -1.55873E-03 | 5.84821E-06 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.87 | mm | 0.0315 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 12.54 | mm | 0.0502 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 22.67 | mm | 0.0907 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
