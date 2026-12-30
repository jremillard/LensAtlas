# Zoom lens, 5 elements, 38 to 105 mm, f/4.6 to 9.2

- lens: US5684638A/example-1
- source: US5684638A
- example: Example 1, in text.md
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

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 38 | 4.6 | 29.6 | 16.974 | 8.162619 |
| 2 | 63 | 6.5 | 18.9 | 8.283 | 32.550767 |
| 3 | 105 | 9.2 | 11.6 | 2.999 | 73.565815 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.038 | 2 | 1.741 / 52.68 | element 1 |
| 2 | 28.296 | 4.3 | air | asphere |
| 3 | 43.363 | 6.6 | 1.7552 / 27.51 | element 2 |
| 4 | 20.916 | 6.9 | 1.60311 / 60.7 | element 3 |
| 5 | -15.886 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -53.541 | 3 | 1.58423 / 30.49 | element 4, asphere |
| 8 | -27.455 | 5.1 | air | asphere |
| 9 | -12.27 | 1.8 | 1.72916 / 54.68 | element 5 |
| 10 | -64.593 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 6.2014E-05 | 3.8023E-07 | 1.0307E-09 | 3.6E-11 |
| 7 | 0 | 3.8825E-05 | 1.3055E-07 | -6.4444E-10 | 2.8119E-11 |
| 8 | 0 | 3.9882E-06 | 8.4194E-08 | -3.5484E-09 | 4.0564E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.2 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.5 | mm | 0.13 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.5 | mm | 0.294 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
