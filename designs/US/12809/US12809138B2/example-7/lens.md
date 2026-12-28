# Zoom lens, 11 elements, 20.6 to 39 mm, f/4.1

- lens: US12809138B2/example-7
- source: US12809138B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.6 to 39
- f_number: 4.1
- half_field_deg: 46.4 to 29.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, and image pickup apparatus having
the same". It has 11 elements and 4 aspheric surfaces. The focal length is 20.6 to 39 mm at f/4.1,
with a half field of 46.4 to 29.01 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 20.6 | 4.1 | 46.4 | 18.11 | 1.79 | 2 |
| 2 | 28.4 | 4.1 | 37.29 | 9.58 | 1 | 11.32 |
| 3 | 39 | 4.1 | 29.01 | 1.05 | 2.86 | 18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | air |  |
| 2 | 49.839 | 1.4 | 1.7725 / 49.6 | element 1 |
| 3 | 17.865 | 9.7 | air |  |
| 4 | -74.024 | 1.1 | 1.59282 / 68.6 | element 2 |
| 5 | 26.453 | 2.18 | air |  |
| 6 | 28.144 | 5.42 | 1.8061 / 33.3 | element 3 |
| 7 | 155.531 | d7 | air |  |
| 8 | 24.363 | 3.01 | 1.72916 / 54.7 | element 4 |
| 9 | 133.32 | 2.61 | air |  |
| 10 | infinity | 2 | air | stop |
| 11 | 42.759 | 1 | 1.76634 / 35.8 | element 5 |
| 12 | 11.137 | 5.77 | 1.72916 / 54.7 | element 6 |
| 13 | -107.618 | 2.85 | air |  |
| 14 | -20.935 | 1 | 1.53172 / 48.8 | element 7 |
| 15 | 38.508 | 0.15 | air |  |
| 16 | 29.415 | 7 | 1.497 / 81.5 | element 8, asphere |
| 17 | -16.643 | d17 | air | asphere |
| 18 | 26.091 | 0.8 | 1.60342 / 38 | element 9 |
| 19 | 16.431 | 9.3 | air |  |
| 20 | -50.394 | 2.4 | 1.5311 / 55.9 | element 10, asphere |
| 21 | -1001.831 | d21 | air | asphere |
| 22 | -200 | 3.26 | 1.90065 / 31.6 | element 11 |
| 23 | -61.168 | 12.68 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | -5.16959E-05 | -1.53463E-07 | -3.31876E-09 |
| 17 | 0 | 3.33206E-05 | -2.05294E-07 | -1.88875E-09 |
| 20 | 0 | -3.57991E-05 | -1.41049E-07 | -1.54522E-09 |
| 21 | 0 | -4.36025E-05 | -1.02183E-07 | -4.60803E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.68 | mm | 0.0507 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.4 deg, position 1 | 17.94 | mm | 0.359 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 28.4 | mm | 0.114 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.68 | mm | 0.0507 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 39 | mm | 0.156 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 12.68 | mm | 0.0507 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
