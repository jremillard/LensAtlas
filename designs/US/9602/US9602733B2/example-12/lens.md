# Zoom lens, 9 elements, 14.35 to 40.95 mm, f/3.64 to 5.83

- lens: US9602733B2/example-12
- source: US9602733B2
- example: Example 12, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.35 to 40.95
- f_number: 3.64 to 5.83
- half_field_deg: 41.64 to 14.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length
is 14.35 to 40.95 mm at f/3.64 to 5.83, with a half field of 41.64 to 14.95 degrees. The table gives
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

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 14.35 | 3.64 | 41.64 | 16.82 | 4.25 | 4 |
| 2 | 24.24 | 4.45 | 24.13 | 5.97 | 8.81 | 5.5 |
| 3 | 40.95 | 5.83 | 14.945 | 0.6 | 12.63 | 13.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.253 | 0.8 | 1.883 / 40.76 | element 1 |
| 2 | 13.01 | 3.5 | air |  |
| 3 | -39.585 | 0.5 | 1.854 / 40.39 | element 2, asphere |
| 4 | 38.478 | 0.2 | air | asphere |
| 5 | 15.857 | 1.5 | 1.94595 / 17.98 | element 3 |
| 6 | 29.708 | d6 | air |  |
| 7 | 8.477 | 3 | 1.76802 / 49.24 | element 4, asphere |
| 8 | 15.849 | 0.6 | 1.8081 / 22.76 | element 5 |
| 9 | 9.273 | 2 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 17.709 | 2 | 1.76802 / 49.24 | element 6, asphere |
| 12 | -15.221 | 0.4 | 1.8081 / 22.76 | element 7 |
| 13 | -35.312 | d13 | air |  |
| 14 | 28.845 | 0.4 | 1.58313 / 59.38 | element 8 |
| 15 | 10.847 | d15 | air | asphere |
| 16 | -23.194 | 2.8 | 1.76802 / 49.24 | element 9 |
| 17 | -15.427 | 12 | air | asphere |
| 18 | infinity | 3 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 6.18405E-05 | 2.82992E-07 | -1.72231E-09 |
| 4 | 0 | 8.80144E-05 | 4.63885E-07 | -7.09644E-10 |
| 7 | 0 | -6.32074E-05 | -5.95081E-07 | -6.00273E-09 |
| 11 | 0 | -1.30179E-04 | -7.86812E-07 | -2.63639E-08 |
| 15 | 0 | 6.45661E-05 | -1.91054E-06 | 0 |
| 17 | 0 | -3.96751E-06 | 1.65529E-08 | -4.60492E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.35 | mm | 0.0574 | printed | TABLE-US-00012 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.64 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 24.24 | mm | 0.097 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 40.95 | mm | 0.164 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
