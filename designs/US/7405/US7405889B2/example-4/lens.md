# Zoom lens, 5 elements, 5.923 to 11.492 mm, f/3.61 to 5.09

- lens: US7405889B2/example-4
- source: US7405889B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.923 to 11.492
- f_number: 3.61 to 5.09
- half_field_deg: 32.7 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. and Olympus Corporation from the patent "Optical system and
imaging system incorporating it". It has 5 elements and 3 aspheric surfaces. The focal length is
5.923 to 11.492 mm at f/3.61 to 5.09, with a half field of 32.7 to 17.5 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 5.923 | 3.61 | 32.7 | 6.09 | 7.1 | 1.22 |
| 2 | 7.997 | 4.16 | 24.8 | 3.53 | 8.99 | 1.21 |
| 3 | 11.492 | 5.09 | 17.5 | 1.3 | 12.17 | 1.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.65 | 1.2 | 1.8061 / 40.92 | element 1 |
| 2 | 3.276 | 1.4 | air | asphere |
| 3 | 6.251 | 1.7 | 1.84666 / 23.78 | element 2 |
| 4 | 16.782 | d4 | air |  |
| 5 | infinity | -0.2 | air | stop |
| 6 | 4.384 | 2.3 | 1.6935 / 53.21 | element 3, asphere |
| 7 | 300 | 0.8 | 1.84666 / 23.78 | element 4 |
| 8 | 6.297 | 2.4 | 1.48749 / 70.23 | element 5 |
| 9 | -13.015 | d9 | air | asphere |
| 10 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.13 | 1.83732E-03 | -2.30469E-05 | 4.01044E-06 | -1.91354E-07 |
| 6 | -0.345 | -5.9887E-05 | 6.13929E-06 | -2.9642E-06 | 8E-07 |
| 9 | 0 | 4.1618E-03 | 9.375E-05 | 6.17499E-05 | 1.48794E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.923 | mm | 0.0237 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 7.997 | mm | 0.032 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 11.492 | mm | 0.046 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
