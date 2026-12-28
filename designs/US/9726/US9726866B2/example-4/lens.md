# Zoom lens, 13 elements, 4.33 to 83.84 mm, f/1.85 to 2.88

- lens: US9726866B2/example-4
- source: US9726866B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.33 to 83.84
- f_number: 1.85 to 2.88
- half_field_deg: 32.43 to 1.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device including
the same". It has 13 elements and 2 aspheric surfaces. The focal length is 4.33 to 83.84 mm at
f/1.85 to 2.88, with a half field of 32.43 to 1.88 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d22 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.33 | 1.85 | 32.43 | 1.24 | 32.11 | 6.21 | 12.52 | 6.64 | 0.999186 |
| 2 | 37.32 | 2.68 | 4.22 | 27.12 | 6.23 | 4.09 | 6.98 | 14.3 | 0.993865 |
| 3 | 83.84 | 2.88 | 1.88 | 31.07 | 2.28 | 3.1 | 12.41 | 9.86 | 0.990471 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.156 | 1.29 | 2.00069 / 25.5 | element 1 |
| 2 | 34.139 | 4.62 | 1.437 / 95.1 | element 2 |
| 3 | -804.569 | 0.17 | air |  |
| 4 | 32.5 | 3.35 | 1.43875 / 94.9 | element 3 |
| 5 | 116.329 | 0.17 | air |  |
| 6 | 44.909 | 1.82 | 1.883 / 40.8 | element 4 |
| 7 | 89.988 | d7 | air |  |
| 8 | 120.894 | 0.6 | 1.95375 / 32.3 | element 5 |
| 9 | 7.651 | 2.84 | air |  |
| 10 | 63.868 | 0.6 | 1.83481 / 42.7 | element 6 |
| 11 | 26.578 | 1.6 | air |  |
| 12 | -16.232 | 0.6 | 1.713 / 53.9 | element 7 |
| 13 | 25.881 | 0.17 | air |  |
| 14 | 20.245 | 1.79 | 2.103 / 18.1 | element 8 |
| 15 | -100.309 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 10.374 | 3.64 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -73.078 | 3.49 | air |  |
| 19 | -77.487 | 0.6 | 1.91082 / 35.3 | element 10 |
| 20 | 10.233 | 0.46 | air |  |
| 21 | 11.144 | 2.64 | 1.55332 / 71.7 | element 11, asphere |
| 22 | -25.87 | d22 | air |  |
| 23 | 16.078 | 2.92 | 1.59522 / 67.7 | element 12 |
| 24 | -14.75 | 0.6 | 2.001 / 29.1 | element 13 |
| 25 | -28.599 | d25 | air |  |
| 26 | infinity | 1.97 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 17 | -0.395101 | -7.22781E-06 | -1.67185E-07 |
| 21 | -1.49619 | -5.51867E-07 | 7.68037E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.33 | mm | 0.0173 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.94 | mm | 0.0358 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.43 deg, position 1 | 2.75 | mm | 0.055 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 37.32 | mm | 0.149 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 16.59 | mm | 0.0664 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.22 deg, position 2 | 2.75 | mm | 0.055 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 83.84 | mm | 0.335 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.16 | mm | 0.0486 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.88 deg, position 3 | 2.75 | mm | 0.055 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.5831): the printed height is that without distortion.
