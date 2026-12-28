# Zoom lens, 10 elements, 18.5 to 54 mm, f/3.49 to 5.8

- lens: US8958007B2/example-2
- source: US8958007B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 54
- f_number: 3.49 to 5.8
- half_field_deg: 36.44 to 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 10 elements and one aspheric surface. The focal length is 18.5 to 54 mm at f/3.49
to 5.8, with a half field of 36.44 to 14.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d10 | d12 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.49 | 36.44 | 36.82 | 2.49 | 1.65 | 37.98 |
| 2 | 32.89 | 4.39 | 22.55 | 12.58 | 2.93 | 1.21 | 52.51 |
| 3 | 54 | 5.8 | 14.2 | 0.95 | 3.6 | 0.54 | 74.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 234.122 | 3.3 | 1.51633 / 64.1 | element 1 |
| 2 | -369.717 | 0.5 | air |  |
| 3 | 38.841 | 1.5 | 1.713 / 53.9 | element 2 |
| 4 | 18.094 | 7.04 | air |  |
| 5 | 174.872 | 1.2 | 1.7725 / 49.6 | element 3 |
| 6 | 21.288 | 4.85 | air |  |
| 7 | 24.017 | 3.2 | 1.76182 / 26.5 | element 4 |
| 8 | 47.796 | d8 | air |  |
| 9 | 56.124 | 2 | 1.51633 / 64.1 | element 5 |
| 10 | -696.875 | d10 | air |  |
| 11 | -33.197 | 0.9 | 1.7725 / 49.6 | element 6 |
| 12 | -249.811 | d12 | air |  |
| 13 | 25.574 | 2.8 | 1.60311 / 60.6 | element 7 |
| 14 | -58.349 | 1.04 | air |  |
| 15 | infinity | 0.99 | air | stop |
| 16 | 17.607 | 2.5 | 1.60311 / 60.6 | element 8 |
| 17 | 55.288 | 2.76 | air |  |
| 18 | -100.236 | 0.7 | 1.738 / 32.3 | element 9 |
| 19 | 18.766 | 3.06 | air |  |
| 20 | 47.624 | 2.5 | 1.58313 / 59.4 | element 10, asphere |
| 21 | -38.69 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | -3.67398E-05 | -1.79951E-08 | -2.58363E-09 | 2.55887E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.98 | mm | 0.152 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.44 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 32.89 | mm | 0.132 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.51 | mm | 0.21 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.55 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 54 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.3 | mm | 0.297 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.2 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
- **Doubtful value** `ih_1` (calculated 12.9577): the printed height is that without distortion.
