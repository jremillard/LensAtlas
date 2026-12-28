# Zoom lens, 10 elements, 55.7 to 200 mm, f/5.1 to 7.24

- lens: US12645058B2/example-3
- source: US12645058B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 55.7 to 200
- f_number: 5.1 to 7.24
- half_field_deg: 13.78 to 3.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus and
image pickup system having the same". It has 10 elements and one aspheric surface. The focal length
is 55.7 to 200 mm at f/5.1 to 7.24, with a half field of 13.78 to 3.91 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d6 | d11 | d15 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 55.7 | 5.1 | 13.78 | 17.43 | 21.33 | 7.98 | 11.61 | 26.82 |
| 2 | 91.48 | 7.24 | 8.49 | 32.81 | 14.7 | 4.47 | 9.24 | 39.34 |
| 3 | 200 | 7.24 | 3.91 | 59.57 | 4.18 | 2.08 | 2.71 | 58.77 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.69 | 1.5 | 1.91082 / 35.2 | element 1 |
| 2 | 32.306 | 5.15 | 1.497 / 81.5 | element 2 |
| 3 | -1123.138 | d3 | air |  |
| 4 | -55.824 | 0.8 | 1.7725 / 49.6 | element 3 |
| 5 | 14.566 | 2.23 | 2.0509 / 26.9 | element 4 |
| 6 | 27.14 | d6 | air |  |
| 7 | infinity | 0.38 | air | stop |
| 8 | 18.758 | 3.3 | 1.48749 / 70.2 | element 5 |
| 9 | -38.617 | 2.78 | air |  |
| 10 | -18.849 | 1 | 1.84666 / 23.9 | element 6 |
| 11 | -31.951 | d11 | air |  |
| 12 | 47.442 | 3.39 | 1.497 / 81.5 | element 7 |
| 13 | -16.471 | 1.17 | air |  |
| 14 | -15.881 | 1.9 | 1.5311 / 55.9 | element 8 |
| 15 | -30.318 | d15 | air | asphere |
| 16 | -109.418 | 1.5 | 1.89286 / 20.4 | element 9 |
| 17 | -33.181 | 0.7 | 1.7725 / 49.6 | element 10 |
| 18 | 29.434 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | 0 | 4.11714E-05 | 9.36576E-08 | -3.25755E-09 | 1.24523E-10 | -1.30291E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 55.7 | mm | 0.223 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 26.82 | mm | 0.107 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.78 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 91.48 | mm | 0.366 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.34 | mm | 0.157 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.49 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 200 | mm | 0.8 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 58.77 | mm | 0.235 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.91 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_2` (calculated 14.0136), `ih_3` (calculated 14.0383): the printed height
  is that without distortion.
