# Zoom lens, 9 elements, 5.33 to 15.45 mm, f/2.79 to 3.56

- lens: US6185048B1/example-2
- source: US6185048B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.33 to 15.45
- f_number: 2.79 to 3.56
- half_field_deg: 32.55 to 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 5.33 to 15.45 mm at f/2.79 to 3.56, with a half field of
32.55 to 12.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.33 | 2.79 | 32.55 | 0.903 | 9.247 | 3.751 | 3.894 | 5.518874 |
| 2 | 9.23 | 3.11 | 20.25 | 5.403 | 4.746 | 2.293 | 3.917 | 6.952726 |
| 3 | 15.45 | 3.56 | 12.4 | 8.75 | 1.4 | 0.936 | 3.51 | 8.716621 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.5585 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 12.72 | 1.068 | air |  |
| 3 | 16.3917 | 3.679 | 1.6968 / 55.53 | element 2 |
| 4 | -84.4913 | d4 | air |  |
| 5 | -48.298 | 0.84 | 1.7725 / 49.6 | element 3 |
| 6 | 5.3611 | 1.827 | air |  |
| 7 | 19.9998 | 0.6 | 1.48749 / 70.21 | element 4 |
| 8 | 8.1444 | 1.8 | 1.84666 / 23.78 | element 5 |
| 9 | 18.379 | d9 | air | asphere |
| 10 | infinity | d10 | air | stop |
| 11 | 5.9522 | 2.3 | 1.58913 / 61.18 | element 6, asphere |
| 12 | -23.5594 | 0.15 | air |  |
| 13 | 8.1391 | 1.5 | 1.60311 / 60.64 | element 7 |
| 14 | 19.5373 | 0.1 | air |  |
| 15 | 12.8481 | 0.7 | 1.84666 / 23.78 | element 8 |
| 16 | 4.0598 | d16 | air |  |
| 17 | 9.9038 | 2.1 | 1.6968 / 55.53 | element 9 |
| 18 | -33.9009 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -3.8188E-04 | -5.4534E-06 | -5.0916E-07 | 1.5222E-08 |
| 11 | -0.2184 | -7.0868E-04 | 2.5182E-05 | -3.9567E-06 | 1.7645E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.33 | mm | 0.0213 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 9.23 | mm | 0.0369 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 15.45 | mm | 0.0618 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
