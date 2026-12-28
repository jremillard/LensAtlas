# Zoom lens, 10 elements, 55.7 to 203.7 mm, f/5.1 to 7.24

- lens: US12645058B2/example-2
- source: US12645058B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 55.7 to 203.7
- f_number: 5.1 to 7.24
- half_field_deg: 13.78 to 3.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus and
image pickup system having the same". It has 10 elements and one aspheric surface. The focal length
is 55.7 to 203.7 mm at f/5.1 to 7.24, with a half field of 13.78 to 3.84 degrees. The table gives 3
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
| 1 | 55.7 | 5.1 | 13.78 | 16.02 | 22.16 | 2.91 | 11.09 | 29.61 |
| 2 | 89.31 | 6.05 | 8.7 | 30.32 | 16.1 | 1.02 | 8.97 | 39.68 |
| 3 | 203.7 | 7.24 | 3.84 | 56.47 | 4.12 | 1 | 1.73 | 58.93 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.531 | 1.5 | 1.91082 / 35.2 | element 1 |
| 2 | 33.042 | 5.15 | 1.497 / 81.5 | element 2 |
| 3 | -301.422 | d3 | air |  |
| 4 | -53.807 | 0.8 | 1.7725 / 49.6 | element 3 |
| 5 | 15.485 | 2.23 | 2.0509 / 26.9 | element 4 |
| 6 | 28.905 | d6 | air |  |
| 7 | infinity | 0.38 | air | stop |
| 8 | 21.214 | 3.3 | 1.48749 / 70.2 | element 5 |
| 9 | -217.922 | 6.03 | air |  |
| 10 | -19.999 | 1 | 1.84666 / 23.9 | element 6 |
| 11 | -37.377 | d11 | air |  |
| 12 | 24.246 | 3.39 | 1.497 / 81.5 | element 7 |
| 13 | -24.401 | 2.49 | air |  |
| 14 | -39.7 | 1.9 | 1.5311 / 55.9 | element 8 |
| 15 | -45.15 | d15 | air | asphere |
| 16 | -642.141 | 1.5 | 1.89286 / 20.4 | element 9 |
| 17 | -40.848 | 0.7 | 1.7725 / 49.6 | element 10 |
| 18 | 22.945 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | 0 | 6.52836E-05 | 1.80332E-07 | -2.40292E-09 | 3.90789E-11 | -1.26282E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 55.7 | mm | 0.223 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 29.61 | mm | 0.118 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.78 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 89.31 | mm | 0.357 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.68 | mm | 0.159 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.7 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 203.7 | mm | 0.815 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 58.93 | mm | 0.236 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.84 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 14.0355), `ih_2` (calculated 14.2014), `ih_3` (calculated
  14.2198): the printed height is that without distortion.
