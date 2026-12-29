# Zoom lens, 12 elements, 14.36 to 140.5 mm, f/3.61 to 4.41

- lens: US6483648B1/example-14
- source: US6483648B1
- example: Example 14, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.36 to 140.5
- f_number: 3.61 to 4.41
- half_field_deg: 37.15 to 4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 12 elements and 5
aspheric surfaces. The focal length is 14.36 to 140.5 mm at f/3.61 to 4.41, with a half field of
37.15 to 4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d18 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.36 | 3.61 | 37.15 | 0.9 | 19.062 | 1.926 | 15.928 | 36.325426 |
| 2 | 45.5 | 3.856 | 12.25 | 20.817 | 6.427 | 10.865 | 9.416 | 51.558949 |
| 3 | 140.5 | 4.412 | 4 | 35 | 1.122 | 35.04 | 0.2 | 54.452213 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.732 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 47.739 | 8.3 | 1.60311 / 60.64 | element 2 |
| 3 | -488.337 | 0.1 | air |  |
| 4 | 42.637 | 4.7 | 1.497 / 81.54 | element 3 |
| 5 | 227.099 | d5 | air |  |
| 6 | 96.419 | 0.85 | 1.8044 / 39.59 | element 4, asphere |
| 7 | 14.529 | 5.956 | air |  |
| 8 | -26.923 | 0.85 | 1.56384 / 60.67 | element 5, asphere |
| 9 | 39.191 | 0.1 | air |  |
| 10 | 24.863 | 4.7 | 1.84666 / 23.78 | element 6 |
| 11 | -37.221 | 1.721 | air |  |
| 12 | -20.88 | 0.75 | 1.7725 / 49.6 | element 7 |
| 13 | 49.565 | d13 | air |  |
| 14 | infinity | 0.85 | air | stop |
| 15 | 21.783 | 3.75 | 1.48749 / 70.23 | element 8, asphere |
| 16 | -23.45 | d16 | air |  |
| 17 | -38.194 | 0.8 | 1.7725 / 49.6 | element 9 |
| 18 | 221.672 | d18 | air |  |
| 19 | 41.619 | 4.98 | 1.497 / 81.54 | element 10 |
| 20 | -20.464 | 0.7 | 1.72047 / 34.71 | element 11 |
| 21 | 187.998 | 0.1 | air |  |
| 22 | 47.492 | 4.2 | 1.60311 / 60.64 | element 12, asphere |
| 23 | -26.561 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 6.7898E-06 | -9.2108E-09 | 1.464E-10 | 0 |
| 8 | 0 | -8.2805E-06 | -5.3194E-08 | -2.6611E-10 | 1.0752E-12 |
| 15 | 0 | -3.4825E-05 | -1.6376E-08 | 2.1716E-10 | -1.6667E-12 |
| 22 | 0 | -1.3153E-05 | 2.2004E-09 | -2.3448E-11 | -3.2741E-14 |
| 23 | 0 | 8.3246E-06 | -3.4485E-09 | -4.3878E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.36 | mm | 0.0574 | printed | lens table of Example 14 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.325 | mm | 0.145 | printed | lens table of Example 14 in text.md |
| f_2 | focal length | position 2 | 45.5 | mm | 0.182 | printed | lens table of Example 14 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.559 | mm | 0.206 | printed | lens table of Example 14 in text.md |
| f_3 | focal length | position 3 | 140.5 | mm | 0.562 | printed | lens table of Example 14 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54.452 | mm | 0.218 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
