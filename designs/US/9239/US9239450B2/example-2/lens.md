# Zoom lens, 13 elements, 3.3 to 31.94 mm, f/1.85 to 2.47

- lens: US9239450B2/example-2
- source: US9239450B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.3 to 31.94
- f_number: 1.85 to 2.47
- half_field_deg: 38.62 to 3.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image-pickup apparatus having
the same". It has 13 elements and 2 aspheric surfaces. The focal length is 3.3 to 31.94 mm at f/1.85
to 2.47, with a half field of 38.62 to 3.23 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d16 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 3.3 | 1.85 | 38.62 | 0.7 | 24.24 | 5.54 | 4.61 |
| 2 | 8.17 | 2.19 | 14.09 | 13.05 | 11.88 | 2.72 | 7.43 |
| 3 | 31.94 | 2.47 | 3.23 | 23.16 | 1.77 | 2.78 | 7.37 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -117.473 | 1.5 | 1.84666 / 23.9 | element 1 |
| 2 | 33.394 | 2.52 | air |  |
| 3 | 1145.825 | 2.56 | 1.60311 / 60.6 | element 2 |
| 4 | -76.822 | 0.16 | air |  |
| 5 | 37.601 | 3.23 | 1.804 / 46.6 | element 3 |
| 6 | -159.216 | 0.14 | air |  |
| 7 | 32.254 | 2.53 | 1.7725 / 49.6 | element 4 |
| 8 | 439.187 | d8 | air |  |
| 9 | 219.534 | 0.8 | 1.83481 / 42.7 | element 5 |
| 10 | 6.785 | 2.23 | air |  |
| 11 | 103.316 | 0.7 | 1.834 / 37.2 | element 6 |
| 12 | 13.379 | 1.93 | air |  |
| 13 | -12.907 | 0.6 | 1.834 / 37.2 | element 7 |
| 14 | -228.826 | 0.3 | air |  |
| 15 | 30.515 | 2.01 | 1.92286 / 18.9 | element 8 |
| 16 | -21.407 | d16 | air |  |
| 17 | infinity | 2.44 | air | stop |
| 18 | 9.904 | 2.85 | 1.58313 / 59.4 | element 9, asphere |
| 19 | -114.14 | 5.02 | air |  |
| 20 | -45.962 | 0.7 | 1.76182 / 26.5 | element 10 |
| 21 | 11.565 | 0.19 | air |  |
| 22 | 14.042 | 2.27 | 1.58313 / 59.4 | element 11, asphere |
| 23 | -20.617 | d23 | air |  |
| 24 | 10.108 | 2.97 | 1.51742 / 52.4 | element 12 |
| 25 | -13.034 | 0.7 | 1.92286 / 18.9 | element 13 |
| 26 | -29.799 | d26 | air |  |
| 27 | infinity | 2.16 | 1.51633 / 64.1 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 18 | -0.87048 | 2.14356E-05 | 3.89318E-07 | -5.07624E-09 |
| 22 | -0.232538 | -1.48468E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.04 | mm | 0.0282 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.62 deg, position 1 | 2.63 | mm | 0.0526 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 8.17 | mm | 0.0327 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.86 | mm | 0.0394 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.09 deg, position 2 | 2.05 | mm | 0.041 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 31.94 | mm | 0.128 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.79 | mm | 0.0392 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.23 deg, position 3 | 1.8 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.26023): the printed height is that without distortion.
