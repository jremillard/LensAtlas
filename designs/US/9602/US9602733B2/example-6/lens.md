# Zoom lens, 10 elements, 14.35 to 40.93 mm, f/3.64 to 5.83

- lens: US9602733B2/example-6
- source: US9602733B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.35 to 40.93
- f_number: 3.64 to 5.83
- half_field_deg: 41.67 to 14.94
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 10 elements and 6 aspheric surfaces. The focal length
is 14.35 to 40.93 mm at f/3.64 to 5.83, with a half field of 41.67 to 14.94 degrees. The table gives
3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 14.35 | 3.64 | 41.67 | 16.83 | 2.99 | 4 |
| 2 | 24.23 | 4.45 | 24.155 | 6.03 | 7.64 | 5.5 |
| 3 | 40.93 | 5.83 | 14.935 | 0.6 | 11.74 | 13.48 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.16 | 0.8 | 1.883 / 40.76 | element 1 |
| 2 | 12.826 | 3.5 | air |  |
| 3 | -41.836 | 0.5 | 1.854 / 40.39 | element 2, asphere |
| 4 | 35.413 | 0.2 | air | asphere |
| 5 | 15.85 | 1.5 | 1.94595 / 17.98 | element 3 |
| 6 | 30.145 | d6 | air |  |
| 7 | 8.576 | 3 | 1.76802 / 49.24 | element 4, asphere |
| 8 | 15.269 | 0.6 | 1.8081 / 22.76 | element 5 |
| 9 | 9.258 | 2 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 18.095 | 2 | 1.76802 / 49.24 | element 6, asphere |
| 12 | -14.664 | 0.4 | 1.8081 / 22.76 | element 7 |
| 13 | -34.251 | 0.6 | air |  |
| 14 | 48.56 | 1.2 | 1.7725 / 49.6 | element 8 |
| 15 | 47.809 | d15 | air |  |
| 16 | 29.318 | 0.4 | 1.58313 / 59.38 | element 9 |
| 17 | 11.178 | d17 | air | asphere |
| 18 | -23.49 | 2.8 | 1.76802 / 49.24 | element 10 |
| 19 | -15.539 | 12 | air | asphere |
| 20 | infinity | 3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 5.23377E-05 | 3.591E-07 | -1.91143E-09 |
| 4 | 0 | 7.7719E-05 | 5.43566E-07 | -7.39929E-10 |
| 7 | 0 | -6.35797E-05 | -5.04553E-07 | -7.00706E-09 |
| 11 | 0 | -1.13191E-04 | -8.65089E-07 | -1.61655E-08 |
| 17 | 0 | 7.55801E-05 | -1.73442E-06 | 0 |
| 19 | 0 | -3.39094E-06 | -1.80999E-08 | 9.58656E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.35 | mm | 0.0574 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.67 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 24.23 | mm | 0.0969 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 40.93 | mm | 0.164 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
