# Zoom lens, 8 elements, 6.46 to 18.61 mm, f/3.31 to 6

- lens: US7859765B2/example-1
- source: US7859765B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.46 to 18.61
- f_number: 3.31 to 6
- half_field_deg: 33.44 to 11.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 8 elements and 7 aspheric surfaces. The focal length is 6.46 to 18.61 mm at
f/3.31 to 6, with a half field of 33.44 to 11.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 6.46 | 3.31 | 33.44 | 0.6 | 12.57 | 5.22 | 4.79 |
| 2 | 10.9 | 4.32 | 18.735 | 3.37 | 5.68 | 4.84 | 9.29 |
| 3 | 18.61 | 6 | 11.02 | 0.6 | 1.5 | 4.72 | 16.35 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.669 | 7.2 | 1.883 / 40.76 | element 1, asphere |
| 2 | infinity | 0.2 | air |  |
| 3 | 12.688 | 1.5 | 1.8061 / 40.92 | element 2, asphere |
| 4 | -462.757 | d4 | air | asphere |
| 5 | -10.258 | 0.8 | 1.883 / 40.76 | element 3 |
| 6 | 14.005 | 1.54 | 1.82114 / 24.06 | element 4 |
| 7 | -34.185 | d7 | air | asphere |
| 8 | infinity | -0.5 | air | stop |
| 9 | 4.98 | 2.3 | 1.58313 / 59.38 | element 5, asphere |
| 10 | 22.87 | 0.58 | 1.84666 / 23.78 | element 6 |
| 11 | 7.514 | 2.5 | 1.59201 / 67.02 | element 7 |
| 12 | -75.687 | d12 | air | asphere |
| 13 | -9.866 | 1 | 1.52542 / 55.78 | element 8, asphere |
| 14 | -18.904 | d14 | air |  |
| 15 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 16 | infinity | 0.27 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -6.995 | 8.86364E-05 | -1.36794E-06 | 9.48088E-08 | -1.27868E-09 |
| 3 | 0 | -8.08906E-04 | 4.52266E-07 | -1.05791E-06 | 0 |
| 4 | 13073.884 | -1.96823E-04 | -1.48392E-05 | -5.72156E-07 | 4.81467E-09 |
| 7 | 0 | -1.20746E-04 | 5.92893E-06 | -2.74132E-07 | 1.07999E-08 |
| 9 | 0 | -2.41925E-04 | 4.71805E-06 | 3.967E-08 | 0 |
| 12 | 0 | 1.81119E-03 | 8.4161E-05 | 3.96164E-07 | 7.96156E-07 |
| 13 | -11.682 | -1.68789E-03 | 5.61511E-05 | -4.53373E-07 | -1.35706E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.46 | mm | 0.0258 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.95 | mm | 0.0238 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.44 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.45 | mm | 0.0418 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 18.61 | mm | 0.0744 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 17.51 | mm | 0.07 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
