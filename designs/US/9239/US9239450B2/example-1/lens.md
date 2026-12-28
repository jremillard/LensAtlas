# Zoom lens, 13 elements, 3.81 to 36.88 mm, f/1.85 to 2.88

- lens: US9239450B2/example-1
- source: US9239450B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.81 to 36.88
- f_number: 1.85 to 2.88
- half_field_deg: 34.67 to 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image-pickup apparatus having
the same". It has 13 elements and 2 aspheric surfaces. The focal length is 3.81 to 36.88 mm at
f/1.85 to 2.88, with a half field of 34.67 to 4.7 degrees. The table gives 3 positions.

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
| 1 | 3.81 | 1.85 | 34.67 | 0.89 | 22.96 | 5.45 | 5.19 |
| 2 | 5.91 | 2.16 | 22.93 | 7.24 | 16.6 | 3.91 | 6.72 |
| 3 | 36.88 | 2.88 | 4.7 | 22.08 | 1.76 | 3.5 | 7.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -63.208 | 1.5 | 1.84666 / 23.9 | element 1 |
| 2 | 51.331 | 1.73 | air |  |
| 3 | 1468.263 | 3.18 | 1.60311 / 60.6 | element 2 |
| 4 | -55.161 | 0.16 | air |  |
| 5 | 43.32 | 4.51 | 1.804 / 46.6 | element 3 |
| 6 | -87.75 | 0.14 | air |  |
| 7 | 27.022 | 2.64 | 1.7725 / 49.6 | element 4 |
| 8 | 60.837 | d8 | air |  |
| 9 | 105.593 | 0.8 | 1.83481 / 42.7 | element 5 |
| 10 | 6.455 | 2.77 | air |  |
| 11 | -36.862 | 0.7 | 1.83481 / 42.7 | element 6 |
| 12 | 71.649 | 0.8 | air |  |
| 13 | -19.965 | 0.6 | 1.804 / 46.6 | element 7 |
| 14 | 41.334 | 0.47 | air |  |
| 15 | 21.352 | 1.79 | 1.92286 / 18.9 | element 8 |
| 16 | -42.672 | d16 | air |  |
| 17 | infinity | 2.44 | air | stop |
| 18 | 10.555 | 2.81 | 1.58313 / 59.4 | element 9, asphere |
| 19 | -80.035 | 5.19 | air |  |
| 20 | -85.967 | 0.7 | 1.76182 / 26.5 | element 10 |
| 21 | 12.102 | 0.26 | air |  |
| 22 | 16.137 | 2.33 | 1.58313 / 59.4 | element 11, asphere |
| 23 | -23.033 | d23 | air |  |
| 24 | 11.593 | 2.98 | 1.60311 / 60.6 | element 12 |
| 25 | -18.419 | 0.7 | 1.92286 / 18.9 | element 13 |
| 26 | -61.971 | d26 | air |  |
| 27 | infinity | 2.16 | 1.51633 / 64.1 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 18 | -0.917104 | 4.1971E-06 | 1.71587E-07 | -1.29887E-09 |
| 22 | -1.08261 | -7.66519E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.81 | mm | 0.0152 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.61 | mm | 0.0304 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.67 deg, position 1 | 2.63 | mm | 0.0526 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 5.91 | mm | 0.0236 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.14 | mm | 0.0366 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.93 deg, position 2 | 2.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 36.88 | mm | 0.148 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.55 | mm | 0.0382 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.7 deg, position 3 | 3.03 | mm | 0.0606 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.30692), `ih_2` (calculated 2.43875): the printed height
  is that without distortion.
