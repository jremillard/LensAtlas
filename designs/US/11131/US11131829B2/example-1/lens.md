# Zoom lens, 12 elements, 16 to 47.04 mm, f/3.5 to 5.82

- lens: US11131829B2/example-1
- source: US11131829B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16 to 47.04
- f_number: 3.5 to 5.82
- half_field_deg: 37.77 to 16.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
12 elements and 2 aspheric surfaces. The focal length is 16 to 47.04 mm at f/3.5 to 5.82, with a
half field of 37.77 to 16.19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 16 | 3.5 | 37.77 | 22.36 | 1.45 | 2.15 | 10.94 |
| 2 | 40.49 | 5.3 | 18.64 | 2.57 | 2.47 | 6.17 | 22.37 |
| 3 | 47.04 | 5.82 | 16.19 | 0.95 | 2.76 | 6.73 | 26.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.656 | 1.25 | 1.7725 / 49.6 | element 1 |
| 2 | 11.858 | 6.18 | air |  |
| 3 | -48.48 | 0.65 | 1.6516 / 58.5 | element 2 |
| 4 | 27.41 | 0.15 | air |  |
| 5 | 19.712 | 2.04 | 2.00069 / 25.5 | element 3 |
| 6 | 39.893 | d6 | air |  |
| 7 | 12.302 | 2.92 | 1.55332 / 71.7 | element 4, asphere |
| 8 | -262.812 | 1 | air | asphere |
| 9 | infinity | 1 | air | stop |
| 10 | 10.894 | 2.78 | 1.497 / 81.5 | element 5 |
| 11 | 57.069 | 0.6 | 1.91082 / 35.3 | element 6 |
| 12 | 9.11 | 1.95 | air |  |
| 13 | 51.299 | 1.45 | 1.65844 / 50.9 | element 7 |
| 14 | -50.88 | d14 | air |  |
| 15 | 13.417 | 2.34 | 1.59282 / 68.6 | element 8 |
| 16 | -130.546 | d16 | air |  |
| 17 | 29.191 | 0.8 | 1.58913 / 61.1 | element 9 |
| 18 | 9.511 | 1.46 | air |  |
| 19 | -839.707 | 3.42 | 1.59551 / 39.2 | element 10 |
| 20 | -9.442 | 0.8 | 1.83481 / 42.7 | element 11 |
| 21 | 158.727 | 3.17 | air |  |
| 22 | 38.364 | 2.59 | 1.6779 / 55.3 | element 12 |
| 23 | -96.108 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -6.4369E-05 | -4.37214E-07 | -8.59583E-09 | -5.13124E-10 |
| 8 | 0 | -1.5216E-05 | -2.01862E-07 | -1.84795E-08 | -3.66927E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16 | mm | 0.064 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.94 | mm | 0.0438 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.77 deg, position 1 | 12.4 | mm | 0.248 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 40.49 | mm | 0.162 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.37 | mm | 0.0895 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.64 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 47.04 | mm | 0.188 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 26.27 | mm | 0.105 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 16.19 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 11.3109): the printed height is that without distortion.
