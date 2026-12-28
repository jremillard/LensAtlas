# Zoom lens, 9 elements, 14.35 to 40.95 mm, f/3.71 to 5.95

- lens: US9602733B2/example-4
- source: US9602733B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.35 to 40.95
- f_number: 3.71 to 5.95
- half_field_deg: 41.66 to 14.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length
is 14.35 to 40.95 mm at f/3.71 to 5.95, with a half field of 41.66 to 14.96 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 14.35 | 3.71 | 41.655 | 17.85 | 3.03 | 4.01 |
| 2 | 24.24 | 4.54 | 24.47 | 6.44 | 8.01 | 5.5 |
| 3 | 40.95 | 5.95 | 14.96 | 0.6 | 13.31 | 12.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.337 | 0.8 | 1.854 / 40.39 | element 1, asphere |
| 2 | 11.503 | 3.5 | air |  |
| 3 | -50.991 | 0.5 | 1.60875 / 59.65 | element 2, asphere |
| 4 | -3754.01 | 0.2 | air |  |
| 5 | 16.781 | 1.5 | 1.94595 / 17.98 | element 3 |
| 6 | 26.49 | d6 | air |  |
| 7 | 11.217 | 2.1 | 1.76802 / 49.24 | element 4, asphere |
| 8 | 36.463 | 1 | air |  |
| 9 | infinity | 2.01 | air | stop |
| 10 | 23.706 | 0.6 | 1.62477 / 30.77 | element 5 |
| 11 | 6.394 | 3.02 | 1.497 / 81.54 | element 6 |
| 12 | -1641.6 | 0.62 | air | asphere |
| 13 | 59.1 | 1.2 | 1.75436 / 47.95 | element 7 |
| 14 | -198.035 | d14 | air |  |
| 15 | 151.484 | 0.4 | 1.58313 / 59.38 | element 8 |
| 16 | 13.524 | d16 | air | asphere |
| 17 | 187.064 | 3.3 | 1.76802 / 49.24 | element 9 |
| 18 | -37.355 | 12 | air | asphere |
| 19 | infinity | 3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.26103E-05 | -3.51161E-07 | 1.69708E-09 |
| 3 | 0 | -2.07382E-05 | 6.5518E-07 | -2.8677E-09 |
| 7 | 0 | -2.19373E-05 | -1.73068E-07 | -8.86085E-10 |
| 12 | 0 | 1.45493E-04 | 1.68176E-06 | 7.77713E-09 |
| 16 | 0 | 3.86039E-05 | -1.06197E-06 | 0 |
| 18 | 0 | -1.2849E-05 | -1.43475E-08 | 1.77178E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.35 | mm | 0.0574 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.655 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 24.24 | mm | 0.097 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 40.95 | mm | 0.164 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
