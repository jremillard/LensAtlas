# Zoom lens, 12 elements, 14.4 to 29.1 mm, f/4.1 to 6.4

- lens: US12625353B2/example-5
- source: US12625353B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.4 to 29.1
- f_number: 4.1 to 6.4
- half_field_deg: 43.34 to 25.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and apparatus including the same".
It has 12 elements and 4 aspheric surfaces. The focal length is 14.4 to 29.1 mm at f/4.1 to 6.4,
with a half field of 43.34 to 25.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4 | 4.1 | 43.34 | 15.56 | 2.53 | 2.87 | 2.39 |
| 2 | 20.14 | 5.03 | 34.18 | 8.28 | 3.55 | 3.74 | 7.77 |
| 3 | 29.1 | 6.4 | 25.12 | 1 | 7.06 | 2.89 | 12.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 177.461 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 10.149 | 4.7 | air |  |
| 3 | 2488.244 | 2.5 | 1.5311 / 55.9 | element 2, asphere |
| 4 | 35.412 | 0.48 | air | asphere |
| 5 | 60.238 | 3.41 | 2.0509 / 26.9 | element 3 |
| 6 | -118.172 | d6 | air |  |
| 7 | 123.77 | 3 | 1.48749 / 70.2 | element 4 |
| 8 | -42.89 | 2.49 | air |  |
| 9 | 18.646 | 2.92 | 1.6968 / 55.5 | element 5 |
| 10 | -16.758 | 1 | 1.90043 / 37.4 | element 6 |
| 11 | -63.758 | 1.98 | air |  |
| 12 | infinity | 4.06 | air | stop |
| 13 | 27.377 | 1.5 | 1.83481 / 42.7 | element 7 |
| 14 | 8.44 | 3.35 | 1.497 / 81.5 | element 8 |
| 15 | -27.234 | d15 | air |  |
| 16 | -31.899 | 1 | 1.62588 / 35.7 | element 9 |
| 17 | 100.369 | 1.33 | air |  |
| 18 | -9.441 | 2 | 1.5311 / 55.9 | element 10, asphere |
| 19 | -14.098 | d19 | air | asphere |
| 20 | -234.28 | 1.21 | 1.83481 / 42.7 | element 11 |
| 21 | -70.668 | d21 | air |  |
| 22 | -124.344 | 4.35 | 1.7 / 48.1 | element 12 |
| 23 | -25.845 | 11.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.05129E-04 | 1.14729E-06 | -1.08302E-08 |
| 4 | 0 | -1.52229E-04 | 7.52009E-07 | -1.12431E-08 |
| 18 | 0 | 3.54205E-04 | 6.63452E-06 | -4.7274E-08 |
| 19 | 0 | 2.83084E-04 | 3.72348E-06 | -3.73362E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4 | mm | 0.0576 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.54 | mm | 0.0462 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.34 deg, position 1 | 11.42 | mm | 0.228 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 20.14 | mm | 0.0806 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 11.54 | mm | 0.0462 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 34.18 deg, position 2 | 12.56 | mm | 0.251 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 11.54 | mm | 0.0462 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 25.12 deg, position 3 | 13.22 | mm | 0.264 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
