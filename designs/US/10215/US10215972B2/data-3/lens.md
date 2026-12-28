# Zoom lens, 16 elements, 24.76 to 67.98 mm, f/2.92 to 2.91

- lens: US10215972B2/data-3
- source: US10215972B2
- example: Numerical Value Data 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.76 to 67.98
- f_number: 2.92 to 2.91
- half_field_deg: 41.15 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 16 elements and 3 aspheric surfaces. The focal length is 24.76 to 67.98
mm at f/2.92 to 2.91, with a half field of 41.15 to 17.65 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d20 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.76 | 2.92 | 41.15 | 56.4 | 2.85 | 24.49 | 1.2 | 4.8 |
| 2 | 30.1 | 2.92 | 35.71 | 38.56 | 4.85 | 23.52 | 3.55 | 3.42 |
| 3 | 67.98 | 2.91 | 17.65 | 4.37 | 21.92 | 1.78 | 8.19 | 20.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 165.083 | 2.5 | 1.76385 / 48.5 | element 1, asphere |
| 2 | 36.605 | 11.05 | air |  |
| 3 | -384.87 | 2.3 | 1.7725 / 49.6 | element 2 |
| 4 | 50.205 | 0.15 | air |  |
| 5 | 49.911 | 4.73 | 1.85478 / 24.8 | element 3 |
| 6 | 114.28 | d6 | air |  |
| 7 | -289.456 | 1.9 | 1.80518 / 25.4 | element 4 |
| 8 | 113.45 | 4.83 | 1.7725 / 49.6 | element 5 |
| 9 | -110.509 | 0.15 | air |  |
| 10 | 71.47 | 5.79 | 1.62299 / 58.2 | element 6 |
| 11 | -104.366 | 0.15 | air |  |
| 12 | 40.408 | 4.08 | 1.6968 / 55.5 | element 7 |
| 13 | 117.279 | d13 | air |  |
| 14 | infinity | 2.2 | air |  |
| 15 | -85.144 | 1.3 | 1.883 / 40.8 | element 8, asphere |
| 16 | 56.965 | 2.08 | air |  |
| 17 | -85.145 | 1.3 | 1.83481 / 42.7 | element 9 |
| 18 | 81.183 | 3.56 | 1.80518 / 25.4 | element 10 |
| 19 | -55.401 | 0.7 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | 1217.305 | 1.3 | 1.84666 / 23.9 | element 11 |
| 22 | 30.036 | 5.67 | 1.497 / 81.5 | element 12 |
| 23 | -48.71 | 0.15 | air |  |
| 24 | 38.193 | 4.64 | 1.76385 / 48.5 | element 13 |
| 25 | -197.504 | d25 | air |  |
| 26 | -217.481 | 3.12 | 1.95906 / 17.5 | element 14 |
| 27 | -46.129 | 1.34 | 1.738 / 32.3 | element 15 |
| 28 | 31.367 | d28 | air |  |
| 29 | 88.514 | 5.73 | 1.58313 / 59.4 | element 16 |
| 30 | -81.954 | 38.37 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 9.82513E-07 | 7.25887E-10 | -1.78147E-12 | 1.5876E-15 | -5.28187E-19 |
| 15 | 0 | 8.47133E-07 | 2.5139E-09 | -1.93121E-11 | 3.46857E-14 | 0 |
| 30 | 0 | 1.30471E-07 | -4.75408E-09 | 1.65473E-11 | -3.38681E-14 | 3.09924E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.76 | mm | 0.099 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.37 | mm | 0.153 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.15 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 30.1 | mm | 0.12 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.37 | mm | 0.153 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 35.71 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 67.98 | mm | 0.272 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.37 | mm | 0.153 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.65 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 20.734), `ih_3` (calculated 22.1841): the printed height is
  that without distortion.
