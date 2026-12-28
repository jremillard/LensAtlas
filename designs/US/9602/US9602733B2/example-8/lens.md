# Zoom lens, 8 elements, 14.35 to 40.95 mm, f/3.64 to 5.82

- lens: US9602733B2/example-8
- source: US9602733B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.35 to 40.95
- f_number: 3.64 to 5.82
- half_field_deg: 41.73 to 14.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 8 elements and 6 aspheric surfaces. The focal length
is 14.35 to 40.95 mm at f/3.64 to 5.82, with a half field of 41.73 to 14.84 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 14.35 | 3.64 | 41.735 | 18.64 | 3 | 3.98 |
| 2 | 24.24 | 4.45 | 24.355 | 6.68 | 8.22 | 5.5 |
| 3 | 40.95 | 5.82 | 14.835 | 0.6 | 13.56 | 13.46 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -151.957 | 0.8 | 1.854 / 40.39 | element 1, asphere |
| 2 | 12.201 | 3.5 | air | asphere |
| 3 | 20.576 | 1.5 | 1.94595 / 17.98 | element 2 |
| 4 | 41.055 | d4 | air |  |
| 5 | 10.726 | 2 | 1.76802 / 49.24 | element 3, asphere |
| 6 | 43.535 | 1 | air |  |
| 7 | infinity | 2.01 | air | stop |
| 8 | 23.264 | 0.6 | 1.8 / 29.84 | element 4 |
| 9 | 6.088 | 3.01 | 1.58313 / 59.38 | element 5 |
| 10 | 61.543 | 0.6 | air | asphere |
| 11 | 45.294 | 1.2 | 1.7725 / 49.6 | element 6 |
| 12 | -216.005 | d12 | air |  |
| 13 | 1674.858 | 0.4 | 1.58313 / 59.38 | element 7 |
| 14 | 16.209 | d14 | air | asphere |
| 15 | -401.569 | 3.3 | 1.76802 / 49.24 | element 8 |
| 16 | -27.388 | 12 | air | asphere |
| 17 | infinity | 3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -8.79338E-06 | 1.12267E-07 | -2.28492E-10 |
| 2 | 0 | -5.83277E-05 | -1.21262E-07 | -1.06113E-09 |
| 5 | 0 | -3.81693E-05 | 3.12995E-07 | -1.11374E-08 |
| 10 | 0 | 7.12148E-05 | 2.74101E-06 | -6.4745E-08 |
| 14 | 0 | 5.78771E-05 | -9.50629E-07 | 0 |
| 16 | 0 | -5.55119E-06 | -1.9714E-08 | 2.17516E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.35 | mm | 0.0574 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.735 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 24.24 | mm | 0.097 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 40.95 | mm | 0.164 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
