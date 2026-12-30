# Zoom lens, 12 elements, 14.313 to 97.932 mm, f/3.84 to 6.3

- lens: US9964744B2/example-6
- source: US9964744B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.313 to 97.932
- f_number: 3.84 to 6.3
- half_field_deg: 41.35 to 6.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 10 aspheric surfaces. The focal length is 14.313 to 97.932 mm at
f/3.84 to 6.3, with a half field of 41.35 to 6.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.313 | 3.838 | 41.35 | 0.823 | 15.925 | 1.183 | 4.076 | 14.204381 |
| 2 | 35.034 | 5.356 | 17.15 | 11.615 | 7.41 | 3.377 | 13.318 | 14.212983 |
| 3 | 97.932 | 6.301 | 6.35 | 27.8 | 0.5 | 5.99 | 17.716 | 14.222382 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.565 | 1.1 | 1.84666 / 23.78 | element 1 |
| 2 | 35.029 | 4.737 | 1.603 / 65.44 | element 2 |
| 3 | 124.412 | 0.117 | air |  |
| 4 | 38.826 | 4.135 | 1.59282 / 68.63 | element 3 |
| 5 | 148.038 | d5 | air |  |
| 6 | 137.051 | 0.7 | 1.883 / 40.76 | element 4 |
| 7 | 10.136 | 3.005 | air |  |
| 8 | -20.381 | 0.7 | 1.72903 / 54.04 | element 5, asphere |
| 9 | 88.392 | 0.1 | air | asphere |
| 10 | 20.302 | 1.8 | 1.94595 / 17.98 | element 6 |
| 11 | 74.404 | d11 | air |  |
| 12 | 9.017 | 3.288 | 1.58313 / 59.38 | element 7, asphere |
| 13 | 51.953 | 0.493 | air | asphere |
| 14 | infinity | 0.2 | air | stop |
| 15 | 11.237 | 3.253 | 1.497 / 81.61 | element 8 |
| 16 | -14.346 | 0.5 | 1.90366 / 31.32 | element 9 |
| 17 | 26.641 | 0.143 | air |  |
| 18 | 10.827 | 1.8 | 1.73077 / 40.51 | element 10, asphere |
| 19 | 39.424 | d19 | air | asphere |
| 20 | -238.855 | 0.685 | 1.53071 / 55.69 | element 11, asphere |
| 21 | 9.768 | d21 | air | asphere |
| 22 | -63.044 | 4.68 | 1.53071 / 55.69 | element 12, asphere |
| 23 | -16.643 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -2.5279E-04 | 9.4267E-06 | -1.9601E-07 | 1.8863E-09 | 0 |
| 9 | 0 | -2.1399E-04 | 9.9858E-06 | -2.1128E-07 | 2.1334E-09 | 0 |
| 12 | 0 | -4.4397E-05 | -1.8044E-07 | -6.5472E-09 | -7.211E-10 | -2.6395E-12 |
| 13 | 0 | -2.4019E-04 | 1.5737E-06 | -7.9213E-08 | 1.6915E-09 | -3.5985E-11 |
| 18 | 0 | -3.1055E-04 | 1.5189E-06 | -8.948E-08 | 0 | 0 |
| 19 | 0 | 4.7466E-04 | 1.4171E-06 | 2.4253E-07 | 0 | 0 |
| 20 | 0 | -7.001E-05 | -1.5371E-05 | 3.7198E-07 | -1.5069E-09 | 0 |
| 21 | 0 | -4.7854E-05 | -1.7502E-05 | 2.5789E-07 | 8.973E-11 | 0 |
| 22 | 0 | 7.8257E-06 | 5.4763E-07 | -6.39E-10 | -1.6289E-11 | 0 |
| 23 | 0 | 8.3895E-06 | 9.8844E-08 | 5.5073E-09 | -3.3714E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.313 | mm | 0.0573 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.199 | mm | 0.0568 | printed | lens table of Example 6 in text.md |
| ih_1 | image height of the chief ray, magnitude | 41.35 deg, position 1 | 11.15 | mm | 0.223 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 35.034 | mm | 0.14 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.199 | mm | 0.0568 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 97.932 | mm | 0.392 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.199 | mm | 0.0568 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
