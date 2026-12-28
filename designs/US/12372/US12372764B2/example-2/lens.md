# Zoom lens, 11 elements, 100 to 350 mm, f/5.77 to 8.24

- lens: US12372764B2/example-2
- source: US12372764B2
- example: Numerical Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 350
- f_number: 5.77 to 8.24
- half_field_deg: 12.21 to 3.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 100 to 350 mm at f/5.77
to 8.24, with a half field of 12.21 to 3.54 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d8 | d13 | d17 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 100 | 5.77 | 12.21 | 16.89 | 41.71 | 11.14 | 21 | 53.88 |
| 2 | 187.74 | 7.05 | 6.57 | 59.69 | 26.23 | 6.27 | 12.34 | 82.89 |
| 3 | 350 | 8.24 | 3.54 | 92.8 | 3.6 | 4.09 | 2.19 | 117.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.719 | 4.61 | 1.48749 / 70.2 | element 1 |
| 2 | infinity | 0.15 | air |  |
| 3 | 206.094 | 1.9 | 1.6134 / 44.3 | element 2 |
| 4 | 61.613 | 5.96 | 1.497 / 81.5 | element 3 |
| 5 | 3311.719 | d5 | air |  |
| 6 | -94.238 | 1 | 1.7725 / 49.6 | element 4 |
| 7 | 29.812 | 2.85 | 2.0509 / 26.9 | element 5 |
| 8 | 59.746 | d8 | air |  |
| 9 | infinity | 0.6 | air | stop |
| 10 | 33.8 | 5.49 | 1.48749 / 70.2 | element 6 |
| 11 | -59.212 | 5.76 | air |  |
| 12 | -33.313 | 1.3 | 2.001 / 29.1 | element 7 |
| 13 | -79.764 | d13 | air |  |
| 14 | 669.192 | 3.5 | 1.59282 / 68.6 | element 8 |
| 15 | -38.012 | 8 | air |  |
| 16 | 31.365 | 3 | 1.5311 / 55.9 | element 9, asphere |
| 17 | 27.194 | d17 | air | asphere |
| 18 | 190.513 | 2.22 | 1.95906 / 17.5 | element 10 |
| 19 | -407.02 | 0.95 | 1.804 / 46.5 | element 11 |
| 20 | 42.702 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 16 | 0 | -3.77585E-05 | -1.11836E-07 | 2.47802E-10 | -1.60309E-12 | 7.41207E-15 |
| 17 | 0 | -3.68964E-05 | -1.2756E-07 | 4.90571E-10 | -3.52309E-12 | 1.66624E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 53.88 | mm | 0.216 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 12.21 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 187.74 | mm | 0.751 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 82.89 | mm | 0.332 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.57 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 350 | mm | 1.4 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 117.84 | mm | 0.471 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.54 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_2` (calculated 22.2207), `ih_3` (calculated 22.1327): the printed height
  is that without distortion.
