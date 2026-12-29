# Zoom lens, 5 elements, 38 to 105 mm, f/4.6 to 9.2

- lens: US5684638A/example-10
- source: US5684638A
- example: Example 10, in text.md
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
ratio". It has 5 elements and 4 aspheric surfaces. The focal length is 38 to 105 mm at f/4.6 to 9.2,
with a half field of 29.6 to 11.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d8 | d10 |
|---|---|---|---|---|---|---|---|
| 1 | 38 | 4.6 | 29.6 | 5.5 | 16.407 | 4.685 | 7.472203 |
| 2 | 63 | 6.5 | 18.9 | 5.447 | 8.104 | 4.861 | 30.484788 |
| 3 | 105 | 9.2 | 11.6 | 5.24 | 2.998 | 5 | 69.025529 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.79 | 2 | 1.72916 / 54.68 | element 1, asphere |
| 2 | 21.539 | d2 | air |  |
| 3 | 83.346 | 4 | 1.80518 / 25.43 | element 2, asphere |
| 4 | 31.29 | 5.7 | 1.56873 / 63.16 | element 3 |
| 5 | -14.325 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -25.798 | 3 | 1.58423 / 30.49 | element 4, asphere |
| 8 | -17.169 | d8 | air |  |
| 9 | -12.318 | 1.8 | 1.72916 / 54.68 | element 5, asphere |
| 10 | -98.478 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.1554E-05 | -2.387E-07 | -2.1047E-09 | 5.2734E-12 |
| 3 | 0 | -8.2534E-06 | -1.7056E-07 | 6.3689E-10 | -1.1925E-11 |
| 7 | 0 | 5.7554E-06 | 1.8904E-07 | 2.8612E-09 | -3.9082E-11 |
| 9 | 0 | 1.186E-06 | -4.7085E-08 | -3.0473E-09 | 2.6984E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | lens table of Example 10 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.5 | mm | 0.051 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | lens table of Example 10 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.5 | mm | 0.122 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | lens table of Example 10 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69 | mm | 0.276 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
