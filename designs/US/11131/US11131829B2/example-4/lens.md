# Zoom lens, 18 elements, 18.52 to 130.97 mm, f/3.4 to 5.88

- lens: US11131829B2/example-4
- source: US11131829B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.52 to 130.97
- f_number: 3.4 to 5.88
- half_field_deg: 36.42 to 5.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
18 elements and 5 aspheric surfaces. The focal length is 18.52 to 130.97 mm at f/3.4 to 5.88, with a
half field of 36.42 to 5.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d24 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.52 | 3.4 | 36.42 | 0.89 | 18.03 | 3.81 | 2.26 | 10.93 |
| 2 | 49.19 | 4.74 | 15.52 | 16.95 | 6.11 | 2.56 | 3.51 | 25.03 |
| 3 | 130.97 | 5.88 | 5.95 | 34.25 | 1 | 4.87 | 1.2 | 37.77 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.47 | 1.5 | 1.95375 / 32.3 | element 1 |
| 2 | 44.988 | 6.46 | 1.497 / 81.5 | element 2 |
| 3 | -394.474 | 0.15 | air |  |
| 4 | 42.255 | 5.33 | 1.6968 / 55.5 | element 3 |
| 5 | 309.974 | d5 | air |  |
| 6 | 167.105 | 1.4 | 1.8322 / 40.1 | element 4, asphere |
| 7 | 12.387 | 5.28 | air |  |
| 8 | -19.98 | 1 | 1.91082 / 35.3 | element 5 |
| 9 | 84.233 | 0.15 | air |  |
| 10 | 37.035 | 4.53 | 1.89286 / 20.4 | element 6 |
| 11 | -22.741 | 1.65 | air |  |
| 12 | -14.585 | 0.9 | 2.001 / 29.1 | element 7 |
| 13 | -22.893 | d13 | air |  |
| 14 | 26.286 | 2.29 | 1.58313 / 59.4 | element 8, asphere |
| 15 | 852.907 | 2.15 | air | asphere |
| 16 | infinity | 1.35 | air | stop |
| 17 | 19.531 | 8.63 | 1.57099 / 50.8 | element 9 |
| 18 | -86.468 | 0.8 | 1.91082 / 35.3 | element 10 |
| 19 | 24.707 | 1.2 | air |  |
| 20 | 16.065 | 1 | 1.84666 / 23.9 | element 11 |
| 21 | 10.861 | 3.61 | 1.58313 / 59.4 | element 12 |
| 22 | -48.371 | d22 | air | asphere |
| 23 | 17.529 | 2.36 | 1.4971 / 81.6 | element 13, asphere |
| 24 | 563.712 | d24 | air |  |
| 25 | 37.745 | 0.7 | 1.804 / 46.6 | element 14 |
| 26 | 12.672 | 3.87 | air |  |
| 27 | -18.981 | 4.21 | 1.5927 / 35.3 | element 15 |
| 28 | -8.481 | 0.8 | 1.7725 / 49.6 | element 16 |
| 29 | -35.114 | 0.15 | air |  |
| 30 | 31.177 | 5.32 | 1.5927 / 35.3 | element 17 |
| 31 | -29.29 | 0.9 | 1.91082 / 35.3 | element 18 |
| 32 | -89.126 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.48583E-05 | -2.61475E-08 | 2.16828E-10 | 2.78779E-13 |
| 14 | 0 | -3.17509E-07 | 1.88412E-07 | -2.68426E-09 | 1.49908E-11 |
| 15 | 0 | 1.06856E-05 | 2.10923E-07 | -3.1559E-09 | 1.77518E-11 |
| 22 | 0 | 3.16443E-05 | 1.86714E-07 | -7.26255E-09 | 7.76031E-11 |
| 23 | 0 | -2.76218E-05 | 1.71253E-07 | -1.56065E-08 | 1.81299E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.52 | mm | 0.0741 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.93 | mm | 0.0437 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.42 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 49.19 | mm | 0.197 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.03 | mm | 0.1 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.52 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 130.97 | mm | 0.524 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.77 | mm | 0.151 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.95 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 12.9458), `ih_2` (calculated 14.0117), `ih_3` (calculated
  13.9975): the printed height is that without distortion.
