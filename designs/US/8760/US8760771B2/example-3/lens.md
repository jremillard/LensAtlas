# Zoom lens, 15 elements, 18.59 to 131 mm, f/3.51 to 5.88

- lens: US8760771B2/example-3
- source: US8760771B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.59 to 131
- f_number: 3.51 to 5.88
- half_field_deg: 36.31 to 5.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 15 elements and one aspheric surface. The focal length is 18.59 to 131 mm at
f/3.51 to 5.88, with a half field of 36.31 to 5.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d17 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.59 | 3.51 | 36.31 | 1 | 7.85 | 2.91 | 23.69 | 6.47 | 35.699386 |
| 2 | 50 | 4.71 | 15.28 | 22 | 6.05 | 4.71 | 7.04 | 2.94 | 55.359732 |
| 3 | 131 | 5.88 | 5.95 | 40.44 | 1.52 | 9.25 | 1.05 | 1.55 | 72.697723 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | air |  |
| 2 | 136.714 | 1.9 | 1.84666 / 23.8 | element 1 |
| 3 | 61.723 | 8.41 | 1.497 / 81.5 | element 2 |
| 4 | -712.008 | 0.15 | air |  |
| 5 | 55.292 | 6.38 | 1.7725 / 49.6 | element 3 |
| 6 | 218.242 | d6 | air |  |
| 7 | 239.607 | 1.45 | 1.83481 / 42.7 | element 4 |
| 8 | 14.432 | 7.38 | air |  |
| 9 | -44.308 | 1.2 | 1.7725 / 49.6 | element 5 |
| 10 | 71.255 | 0.15 | air |  |
| 11 | 30.488 | 5.77 | 1.84666 / 23.8 | element 6 |
| 12 | -48.245 | 1.1 | 1.83481 / 42.7 | element 7 |
| 13 | 105.391 | d13 | air |  |
| 14 | 114.988 | 2.94 | 1.83481 / 42.7 | element 8 |
| 15 | -38.856 | d15 | air |  |
| 16 | -42.545 | 0.7 | 1.8061 / 40.9 | element 9 |
| 17 | 104.476 | d17 | air |  |
| 18 | 20.554 | 3.7 | 1.53996 / 59.5 | element 10 |
| 19 | -92.362 | 1.18 | air |  |
| 20 | infinity | 3.3 | air | stop |
| 21 | 25.9 | 4.34 | 1.48749 / 70.2 | element 11 |
| 22 | -21.604 | 0.75 | 1.84666 / 23.8 | element 12 |
| 23 | -213.343 | 3.09 | air |  |
| 24 | -46.278 | 0.7 | 1.762 / 40.1 | element 13 |
| 25 | 19.9 | 2.11 | 1.84666 / 23.8 | element 14 |
| 26 | 52.323 | d26 | air |  |
| 27 | 114.978 | 3.14 | 1.58313 / 59.4 | element 15, asphere |
| 28 | -31.788 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 27 | 0 | -3.32763E-05 | 7.41615E-08 | -3.14564E-09 | 4.14055E-11 | -2.46577E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.59 | mm | 0.0744 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.7 | mm | 0.143 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.31 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.36 | mm | 0.221 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.28 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.74 | mm | 0.291 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.95 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 12.9809), `ih_2` (calculated 14.0851), `ih_3` (calculated
  14.0104): the printed height is that without distortion.
