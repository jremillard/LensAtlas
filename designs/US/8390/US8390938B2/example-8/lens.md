# Zoom lens, 7 elements, 3.74 to 21.56 mm, f/2.88 to 6

- lens: US8390938B2/example-8
- source: US8390938B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.74 to 21.56
- f_number: 2.88 to 6
- half_field_deg: 51.31 to 9.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 5 aspheric surfaces. The focal length is 3.74 to 21.56 mm at
f/2.88 to 6, with a half field of 51.31 to 9.13 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 3.74 | 2.88 | 51.31 | 21.24 | 2.49 | 3.66 |
| 2 | 9.8 | 4.54 | 19.73 | 6.4 | 10.25 | 3.39 |
| 3 | 21.56 | 6 | 9.13 | 1.5 | 24.29 | 2.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -74.353 | 0.7 | 1.883 / 40.76 | element 1, asphere |
| 2 | 6.93 | 2.5 | air | asphere |
| 3 | 14.744 | 1.9 | 2.1022 / 16.8 | element 2 |
| 4 | 31.398 | d4 | air |  |
| 5 | infinity | 0.3 | air | stop |
| 6 | 5.727 | 1.8 | 1.61881 / 63.85 | element 3, asphere |
| 7 | -22.82 | 0.3 | air | asphere |
| 8 | 8.051 | 1.75 | 1.57099 / 50.8 | element 4 |
| 9 | -17.795 | 0.6 | 1.90366 / 31.32 | element 5 |
| 10 | 4.701 | 0.8 | air |  |
| 11 | 15.493 | 1.1 | 1.531 / 55.6 | element 6 |
| 12 | -38.885 | d12 | air |  |
| 13 | -12.297 | 1.3 | 1.883 / 40.76 | element 7 |
| 14 | -6.969 | d14 | air | asphere |
| 15 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.4 | air |  |
| 17 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.99446E-05 | -9.63628E-07 | 2.04237E-10 | 0 |
| 2 | -3.135 | 7.80651E-04 | -6.85124E-06 | 2.07357E-08 | -3.80663E-10 |
| 6 | 0.136 | -7.37642E-04 | 6.42851E-05 | -1.15529E-05 | 7.546E-07 |
| 7 | 0 | 6.91906E-05 | 6.98701E-05 | -1.11219E-05 | 8.38141E-07 |
| 14 | 0 | 1.10831E-03 | -8.00999E-06 | 1.76E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.74 | mm | 0.015 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.95 | mm | 0.0198 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 51.31 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 9.8 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.67 | mm | 0.0187 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 21.56 | mm | 0.0862 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.89 | mm | 0.0156 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih_1`
  (calculated 5.60528). The patent means something else, or the number was misread.
