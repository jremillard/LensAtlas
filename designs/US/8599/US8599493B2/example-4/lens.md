# Zoom lens, 14 elements, 3.65 to 41.4 mm, f/1.65 to 3

- lens: US8599493B2/example-4
- source: US8599493B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.65 to 41.4
- f_number: 1.65 to 3
- half_field_deg: 39.46 to 4.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 2 aspheric surfaces. The focal length is 3.65 to 41.4 mm
at f/1.65 to 3, with a half field of 39.46 to 4.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d18 | d23 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.65 | 1.65 | 39.46 | 0.7 | 32.43 | 7.85 | 7.28 | 0.47919 |
| 2 | 18.78 | 2.68 | 9.08 | 23.45 | 9.69 | 3.66 | 11.47 | 0.47384 |
| 3 | 41.4 | 3 | 4.14 | 30.63 | 2.5 | 5.15 | 9.98 | 0.465249 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.163 | 1.8 | 1.84666 / 23.9 | element 1 |
| 2 | 36.085 | 8.93 | air |  |
| 3 | -130.078 | 3.05 | 1.48749 / 70.2 | element 2 |
| 4 | -59.523 | 2.36 | air |  |
| 5 | -39.084 | 1.7 | 1.8061 / 33.3 | element 3 |
| 6 | -165.779 | 1 | air |  |
| 7 | -133.101 | 4.29 | 1.7725 / 49.6 | element 4 |
| 8 | -46.711 | 0.2 | air |  |
| 9 | 55.726 | 6.14 | 1.60311 / 60.6 | element 5 |
| 10 | -119.611 | 0.15 | air |  |
| 11 | 31.791 | 4.14 | 1.60311 / 60.6 | element 6 |
| 12 | 103.781 | d12 | air |  |
| 13 | 51.01 | 0.7 | 1.83481 / 42.7 | element 7 |
| 14 | 7.589 | 4.55 | air |  |
| 15 | -26.077 | 0.6 | 1.804 / 46.6 | element 8 |
| 16 | 21.153 | 0.59 | air |  |
| 17 | 16.354 | 2.7 | 1.92286 / 18.9 | element 9 |
| 18 | 207.3 | d18 | air |  |
| 19 | infinity | 0.8 | air | stop |
| 20 | 9.088 | 3.81 | 1.58313 / 59.4 | element 10, asphere |
| 21 | -148.405 | 2.04 | air | asphere |
| 22 | 18.997 | 0.7 | 1.834 / 37.2 | element 11 |
| 23 | 8.238 | d23 | air |  |
| 24 | 13.621 | 1.64 | 1.60311 / 60.6 | element 12 |
| 25 | -27.967 | 0.18 | air |  |
| 26 | 21.806 | 2.07 | 1.60311 / 60.6 | element 13 |
| 27 | -12.812 | 0.6 | 1.84666 / 23.9 | element 14 |
| 28 | 71.718 | d28 | air |  |
| 29 | infinity | 4.2 | 1.51633 / 64.1 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A5 | A7 | A9 |
|---|---|---|---|---|---|
| 20 | -0.837642 | 6.94049E-05 | 1.07499E-05 | -1.69733E-08 | 9.18329E-10 |
| 21 | 0 | 8.77406E-05 | 1.98132E-05 | -2.83062E-07 | 2.65667E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.65 | mm | 0.0146 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.47 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.46 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 18.78 | mm | 0.0751 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.47 | mm | 0.00939 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.08 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 41.4 | mm | 0.166 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.47 | mm | 0.0207 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.14 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_1` (calculated 0.47919): printed BF 0.47, the table's spaces give a
  paraxial focus of 0.479 (rounding).
- **Doubtful value** `ih_1` (calculated 2.65605): the printed height is that without distortion.
