# Zoom lens, 13 elements, 3.9 to 115.42 mm, f/1.85 to 3.3

- lens: US9726866B2/example-2
- source: US9726866B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.9 to 115.42
- f_number: 1.85 to 3.3
- half_field_deg: 35.23 to 1.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device including
the same". It has 13 elements and 2 aspheric surfaces. The focal length is 3.9 to 115.42 mm at
f/1.85 to 3.3, with a half field of 35.23 to 1.37 degrees. The table gives 3 positions.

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
| 1 | 3.9 | 1.85 | 35.23 | 0.83 | 38.98 | 6.55 | 12.11 | 7.93 | 0.993834 |
| 2 | 42.44 | 2.94 | 3.71 | 33.21 | 6.6 | 3.86 | 7.59 | 15.15 | 0.991053 |
| 3 | 115.42 | 3.3 | 1.37 | 38.15 | 1.66 | 3.09 | 16.35 | 7.15 | 0.988195 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 156.468 | 1.65 | 1.8061 / 33.3 | element 1 |
| 2 | 48.625 | 5.92 | 1.437 / 95.1 | element 2 |
| 3 | -179.01 | 0.17 | air |  |
| 4 | 65.127 | 2.83 | 1.497 / 81.5 | element 3 |
| 5 | 432.018 | 0.17 | air |  |
| 6 | 35.27 | 4.29 | 1.59522 / 67.7 | element 4 |
| 7 | 139.631 | d7 | air |  |
| 8 | 220.919 | 0.66 | 1.883 / 40.8 | element 5 |
| 9 | 7.915 | 3.1 | air |  |
| 10 | 487.28 | 0.6 | 2.00069 / 25.5 | element 6 |
| 11 | 50.122 | 1.3 | air |  |
| 12 | -21.009 | 0.6 | 1.91082 / 35.3 | element 7 |
| 13 | 42.671 | 0.17 | air |  |
| 14 | 23.455 | 2.02 | 2.10205 / 16.8 | element 8 |
| 15 | -73.508 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 11.018 | 3.24 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -217.714 | 3.64 | air |  |
| 19 | -97.507 | 0.6 | 1.8061 / 33.3 | element 10 |
| 20 | 12.376 | 0.52 | air |  |
| 21 | 18.354 | 2.21 | 1.55332 / 71.7 | element 11, asphere |
| 22 | -29.919 | d22 | air |  |
| 23 | 15.788 | 3.01 | 1.59522 / 67.7 | element 12 |
| 24 | -14.064 | 0.6 | 1.90366 / 31.3 | element 13 |
| 25 | -29.892 | d25 | air |  |
| 26 | infinity | 1.97 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 17 | -0.248235 | -1.62827E-05 | -1.20469E-07 |
| 21 | -5.8865 | 3.74746E-05 | -5.23611E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.9 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.22 | mm | 0.0409 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.23 deg, position 1 | 2.75 | mm | 0.055 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 42.44 | mm | 0.17 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 17.44 | mm | 0.0698 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.71 deg, position 2 | 2.75 | mm | 0.055 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 115.42 | mm | 0.462 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.45 | mm | 0.0577 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.37 deg, position 3 | 2.75 | mm | 0.055 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.53386): the printed height is that without distortion.
