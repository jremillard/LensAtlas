# Zoom lens, 19 elements, 24.7 to 50.48 mm, f/4.12

- lens: US8867143B2/example-4
- source: US8867143B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 50.48
- f_number: 4.12
- half_field_deg: 41.22 to 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 19 elements and one aspheric surface. The focal length is 24.7 to 50.48
mm at f/4.12, with a half field of 41.22 to 23.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d37 |
|---|---|---|---|---|---|---|
| 1 | 24.7 | 4.12 | 41.22 | 1.21 | 23.07 | 37.48 |
| 2 | 35.15 | 4.12 | 31.61 | 15.76 | 10.29 | 45.52 |
| 3 | 50.48 | 4.12 | 23.2 | 30.36 | 0.31 | 56.09 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1618.788 | 1.8 | 1.85026 / 32.3 | element 1 |
| 2 | 53.723 | 9 | 1.7495 / 35.3 | element 2 |
| 3 | 336.311 | 0.15 | air |  |
| 4 | 62.893 | 8 | 1.51742 / 52.4 | element 3 |
| 5 | 8285.464 | d5 | air |  |
| 6 | 47.754 | 1.3 | 1.72903 / 54 | element 4, asphere |
| 7 | 15.087 | 11.35 | air |  |
| 8 | -40.19 | 1 | 1.6968 / 55.5 | element 5 |
| 9 | 42.175 | 0.15 | air |  |
| 10 | 31.019 | 6.1 | 1.71736 / 29.5 | element 6 |
| 11 | -46.487 | 1.5 | air |  |
| 12 | -27.605 | 1.2 | 1.80809 / 22.8 | element 7 |
| 13 | -37.805 | d13 | air |  |
| 14 | infinity | 1.5 | air |  |
| 15 | -181.794 | 2 | 1.43875 / 94.9 | element 8 |
| 16 | -29.039 | 0.48 | air |  |
| 17 | infinity | 0.5 | air | stop |
| 18 | -66.842 | 1.35 | 1.84666 / 23.9 | element 9 |
| 19 | 28.128 | 0.84 | air |  |
| 20 | 49.584 | 3 | 1.90366 / 31.3 | element 10 |
| 21 | -52.34 | 0.15 | air |  |
| 22 | 25.212 | 2.5 | 1.497 / 81.5 | element 11 |
| 23 | 113.336 | 2.24 | air |  |
| 24 | -33.255 | 1.23 | 1.64 / 60.1 | element 12 |
| 25 | 300.546 | 2.13 | air |  |
| 26 | -65.277 | 1.5 | 1.59282 / 68.6 | element 13 |
| 27 | 44.277 | 6 | 1.6398 / 34.5 | element 14 |
| 28 | -28.176 | 7.79 | air |  |
| 29 | infinity | 6.06 | air |  |
| 30 | 286.846 | 3.6 | 1.497 / 81.5 | element 15 |
| 31 | -28.198 | 0.07 | air |  |
| 32 | 54.81 | 5.81 | 1.497 / 81.5 | element 16 |
| 33 | -25.109 | 1.14 | 2.00069 / 25.5 | element 17 |
| 34 | -72.291 | 2 | air |  |
| 35 | 112.921 | 5.5 | 1.7495 / 35.3 | element 18 |
| 36 | -28.384 | 1.5 | 1.804 / 46.6 | element 19 |
| 37 | 31.949 | d37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 5.81245E-06 | -1.11498E-09 | 1.14837E-12 | 1.23775E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.48 | mm | 0.15 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.22 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 35.15 | mm | 0.141 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.52 | mm | 0.182 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 31.61 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 50.48 | mm | 0.202 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.09 | mm | 0.224 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 23.2 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 20.5412), `ih_3` (calculated 22.4257): the printed height
  is that without distortion.
