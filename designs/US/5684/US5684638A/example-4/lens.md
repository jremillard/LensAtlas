# Zoom lens, 5 elements, 38 to 105 mm, f/4.6 to 9.2

- lens: US5684638A/example-4
- source: US5684638A
- example: Example 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 105
- f_number: 4.6 to 9.2
- half_field_deg: 29.6 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two-unit zoom lens system having high zoom
ratio". It has 5 elements and 3 aspheric surfaces. The focal length is 38 to 105 mm at f/4.6 to 9.2,
with a half field of 29.6 to 11.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 38 | 4.6 | 29.6 | 14.507 | 7.957623 |
| 2 | 63 | 6.5 | 18.9 | 7.35 | 30.360858 |
| 3 | 105 | 9.2 | 11.6 | 2.998 | 68.006739 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 2 | 1.72916 / 54.68 | element 1, asphere |
| 2 | 40.585 | 4.5 | air | asphere |
| 3 | 32.237 | 2.5 | 1.834 / 37.16 | element 2 |
| 4 | 14.188 | 8.8 | 1.58913 / 61.18 | element 3 |
| 5 | -15.366 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -44.86 | 3 | 1.6727 / 32.1 | element 4, asphere |
| 8 | -32.728 | 5.9 | air |  |
| 9 | -10.98 | 1.8 | 1.72916 / 54.68 | element 5 |
| 10 | -39.707 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.6806E-05 | 3.4409E-07 | -1.4305E-09 | -1.1082E-11 |
| 2 | 0 | 2.2806E-05 | 7.268E-07 | 9.4648E-10 | -1.2305E-11 |
| 7 | 0 | 4.4567E-05 | 1.4847E-07 | 3.8848E-09 | -2.364E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.4 | mm | 0.122 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 68 | mm | 0.272 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: the patent prints P = 0.10000 for surface 7. It is read as 0.10000 x 10, which gives a
  sharper image.
