# Zoom lens, 11 elements, 4.02 to 27.19 mm, f/2.88 to 3.18

- lens: US9239450B2/example-4
- source: US9239450B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.02 to 27.19
- f_number: 2.88 to 3.18
- half_field_deg: 33.24 to 3.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image-pickup apparatus having
the same". It has 11 elements and 4 aspheric surfaces. The focal length is 4.02 to 27.19 mm at
f/2.88 to 3.18, with a half field of 33.24 to 3.79 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.02 | 2.88 | 33.24 | 1.07 | 18.41 | 3 | 1.21 |
| 2 | 8.06 | 3.04 | 16.25 | 9.02 | 10.46 | 2.49 | 1.72 |
| 3 | 27.19 | 3.18 | 3.79 | 18.73 | 0.75 | 2.06 | 2.15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.272 | 1.19 | 1.92286 / 18.9 | element 1 |
| 2 | 21.883 | 3.17 | 1.713 / 53.9 | element 2 |
| 3 | 74.166 | 0.17 | air |  |
| 4 | 25.034 | 2.23 | 1.883 / 40.8 | element 3 |
| 5 | 69.463 | d5 | air |  |
| 6 | 489.519 | 0.68 | 2.001 / 29.1 | element 4 |
| 7 | 8.354 | 2.88 | air |  |
| 8 | -36.02 | 0.56 | 1.70154 / 41.2 | element 5 |
| 9 | 9.759 | 2.38 | 1.94595 / 18 | element 6 |
| 10 | 49.874 | d10 | air |  |
| 11 | 8.153 | 0.68 | 1.84666 / 23.9 | element 7 |
| 12 | 7.26 | 1.79 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 6.907 | 4.82 | 1.76802 / 49.2 | element 8, asphere |
| 15 | -14.216 | d15 | air | asphere |
| 16 | -48.237 | 0.67 | 1.82115 / 24.1 | element 9, asphere |
| 17 | 5.665 | 1.42 | air | asphere |
| 18 | 11.711 | 1.95 | 1.744 / 44.8 | element 10 |
| 19 | -7.564 | 0.55 | 1.94595 / 18 | element 11 |
| 20 | -14.906 | 4.48 | air |  |
| 21 | infinity | 2 | 1.51633 / 64.1 |  |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0.496355 | -4.23131E-04 | 3.9521E-07 | -1.9988E-07 |
| 15 | -9.13571 | 4.03772E-04 | 6.01677E-06 | 8.53314E-07 |
| 16 | 248.49 | 1.83299E-04 | -2.27922E-05 | 1.20584E-05 |
| 17 | -0.419812 | -2.15403E-04 | 6.62333E-06 | 7.81993E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.02 | mm | 0.0161 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.8 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.24 deg, position 1 | 2.63 | mm | 0.0526 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 8.06 | mm | 0.0322 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.8 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.25 deg, position 2 | 2.35 | mm | 0.047 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 27.19 | mm | 0.109 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.8 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.79 deg, position 3 | 1.8 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.3282), `ih_2` (calculated 2.29902): the printed height is
  that without distortion.
