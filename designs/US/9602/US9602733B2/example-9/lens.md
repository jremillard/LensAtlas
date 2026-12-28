# Zoom lens, 7 elements, 14.35 to 40.95 mm, f/3.64 to 5.82

- lens: US9602733B2/example-9
- source: US9602733B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.35 to 40.95
- f_number: 3.64 to 5.82
- half_field_deg: 41.77 to 14.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 7 elements and 6 aspheric surfaces. The focal length
is 14.35 to 40.95 mm at f/3.64 to 5.82, with a half field of 41.77 to 14.82 degrees. The table gives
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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 14.35 | 3.64 | 41.77 | 18.88 | 3.02 | 4 |
| 2 | 24.24 | 4.45 | 24.33 | 6.77 | 8.27 | 5.5 |
| 3 | 40.95 | 5.82 | 14.825 | 0.6 | 13.62 | 13.67 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -394.439 | 0.8 | 1.854 / 40.39 | element 1, asphere |
| 2 | 12.656 | 3.5 | air | asphere |
| 3 | 19.832 | 1.5 | 1.94595 / 17.98 | element 2 |
| 4 | 35.488 | d4 | air |  |
| 5 | 10.428 | 2.01 | 1.76802 / 49.24 | element 3, asphere |
| 6 | 43.871 | 1 | air |  |
| 7 | infinity | 2.01 | air | stop |
| 8 | 36.922 | 0.6 | 1.8 / 29.84 | element 4 |
| 9 | 5.793 | 3.02 | 1.7432 / 49.34 | element 5 |
| 10 | 84.526 | d10 | air | asphere |
| 11 | -174.212 | 0.4 | 1.58313 / 59.38 | element 6 |
| 12 | 19.303 | d12 | air | asphere |
| 13 | 5043.898 | 3.3 | 1.76802 / 49.24 | element 7 |
| 14 | -26.88 | 12 | air | asphere |
| 15 | infinity | 3 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -5.85175E-06 | 7.70228E-08 | -1.82684E-10 |
| 2 | 0 | -4.2892E-05 | 5.88567E-09 | -1.59461E-09 |
| 5 | 0 | -1.85849E-05 | 6.90713E-07 | -1.09294E-08 |
| 10 | 0 | 1.99127E-04 | 4.83842E-06 | -4.47976E-09 |
| 12 | 0 | 6.04462E-05 | -7.96093E-07 | 0 |
| 14 | 0 | -1.1372E-06 | -3.43724E-08 | 2.37205E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.35 | mm | 0.0574 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.77 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 24.24 | mm | 0.097 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 40.95 | mm | 0.164 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
