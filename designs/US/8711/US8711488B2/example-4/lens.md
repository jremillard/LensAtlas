# Zoom lens, 6 elements, 4.348 to 12.206 mm, f/3.46 to 6.04

- lens: US8711488B2/example-4
- source: US8711488B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.348 to 12.206
- f_number: 3.46 to 6.04
- half_field_deg: 27.36 to 10.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Optical Logic Inc. from the patent "Zoom lens". It has 6 elements and 9 aspheric
surfaces. The focal length is 4.348 to 12.206 mm at f/3.46 to 6.04, with a half field of 27.36 to
10.44 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.348 | 3.461 | 27.36 | 0.95 | 7.6 | 2 |
| 2 | 8.076 | 4.772 | 15.57 | 2.603 | 2.687 | 5.26 |
| 3 | 12.206 | 6.043 | 10.44 | 0.96 | 1.229 | 8.361 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.5 | 0.7 | 1.5247 / 56.2 | element 1, asphere |
| 2 | 6.2 | 1.9 | air | asphere |
| 3 | infinity | 6.3 | 1.84666 / 23.8 |  |
| 4 | infinity | d4 | air |  |
| 5 | 16.802 | 1 | 1.6209 / 24 | element 2, asphere |
| 6 | -36.26 | 0.35 | air | asphere |
| 7 | -5.639 | 0.5 | 1.618 / 63.4 | element 3 |
| 8 | 26.291 | d8 | air |  |
| 9 | infinity | 0.104 | air | stop |
| 10 | 2.485 | 1.6 | 1.497 / 81.6 | element 4, asphere |
| 11 | -8.539 | 0.1 | air | asphere |
| 12 | 6.652 | 0.52 | 1.585 / 29 | element 5 |
| 13 | 2.691 | d13 | air | asphere |
| 14 | -10.017 | 0.9 | 1.5247 / 56.2 | element 6, asphere |
| 15 | -10.883 | 0.32 | air | asphere |
| 16 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 17 | infinity | 4.6907 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.312882 | -4.692146E-04 | 3.851697E-06 | 0 | 0 | 0 | 0 | 0 |
| 2 | -1.716302 | -3.676289E-05 | -3.737482E-06 | 0 | 0 | 0 | 0 | 0 |
| 5 | -42.51369 | -1.685059E-03 | -8.398551E-05 | 0 | 0 | 0 | 0 | 0 |
| 6 | 56.82753 | -3.446558E-03 | 1.28889E-05 | 0 | 0 | 0 | 0 | 0 |
| 10 | -0.7804816 | 2.211298E-03 | 2.392996E-04 | 0 | 0 | 0 | 0 | 0 |
| 11 | -2.956274 | 4.760735E-04 | 1.790089E-04 | 6.582276E-05 | 5.631601E-08 | 0 | 0 | 0 |
| 13 | 1.002572 | 5.120206E-03 | 1.271446E-03 | 8.629448E-05 | -2.241258E-05 | -2.431634E-05 | -1.512805E-05 | -4.710862E-06 |
| 14 | -2.128425 | -1.271118E-03 | 9.060079E-04 | 0 | 0 | 0 | 0 | 0 |
| 15 | -5.954339 | -4.565401E-03 | 8.930374E-04 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.348 | mm | 0.0174 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.209 | mm | 0.0208 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 8.076 | mm | 0.0323 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.209 | mm | 0.0208 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 12.206 | mm | 0.0488 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.209 | mm | 0.0208 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
