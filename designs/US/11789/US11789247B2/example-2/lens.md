# Zoom lens, 9 elements, 6 to 17.7 mm, f/2.88 to 4.63

- lens: US11789247B2/example-2
- source: US11789247B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 17.7
- f_number: 2.88 to 4.63
- half_field_deg: 47.2 to 24.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
9 elements and 5 aspheric surfaces. The focal length is 6 to 17.7 mm at f/2.88 to 4.63, with a half
field of 47.2 to 24.03 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d9 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.88 | 47.2 | 13.35 | 3.27 | 1.6 | 2.54 | 7.46 |
| 2 | 9.54 | 3.55 | 38 | 7.68 | 1.38 | 3.97 | 5.11 | 7.59 |
| 3 | 17.7 | 4.63 | 24.03 | 2.31 | 1 | 9.14 | 11.47 | 6.28 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.235 | 0.9 | 1.95375 / 32.3 | element 1 |
| 2 | 8.426 | 2 | air |  |
| 3 | 19.344 | 0.85 | 1.59201 / 67 | element 2, asphere |
| 4 | 8.427 | 4.82 | air | asphere |
| 5 | -16.371 | 0.55 | 1.59282 / 68.6 | element 3 |
| 6 | 98.105 | 0.1 | air |  |
| 7 | 23.584 | 1.77 | 1.89286 / 20.4 | element 4 |
| 8 | -487.486 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 7.727 | 2.76 | 1.83441 / 37.3 | element 5, asphere |
| 11 | -46.21 | 0.97 | air | asphere |
| 12 | 1166.166 | 0.45 | 2.0033 / 28.3 | element 6 |
| 13 | 5.309 | 4.74 | 1.497 / 81.5 | element 7 |
| 14 | -10.699 | d14 | air |  |
| 15 | infinity | 0.5 | 1.76802 / 49.2 | element 8 |
| 16 | 23.042 | d16 | air | asphere |
| 17 | -86.366 | 1.9 | 1.72916 / 54.7 | element 9 |
| 18 | -19.555 | d18 | air |  |
| 19 | infinity | 0.59 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.71 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 22 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.05532E-04 | -2.26658E-05 | 5.39564E-07 | -6.98064E-09 | 3.6396E-11 | -7.49084E-15 |
| 4 | 0 | 7.52191E-04 | -1.73757E-05 | -9.7251E-08 | 2.34512E-08 | -6.48403E-10 | 5.45807E-12 |
| 10 | 0 | -7.89213E-05 | -1.20641E-06 | 2.25737E-07 | -1.40333E-08 | 3.88982E-10 | 0 |
| 11 | 0 | 2.61052E-04 | -1.74853E-06 | 2.19879E-07 | -1.39561E-08 | 4.53221E-10 | 0 |
| 16 | 0 | 1.52183E-04 | -9.45471E-06 | 1.79871E-06 | -1.98846E-07 | 1.10274E-08 | -2.40167E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.09 | mm | 0.0404 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.2 deg, position 1 | 6.48 | mm | 0.13 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 9.54 | mm | 0.0382 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.22 | mm | 0.0409 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 38.0 deg, position 2 | 7.46 | mm | 0.149 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 17.7 | mm | 0.0708 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.91 | mm | 0.0356 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 24.03 deg, position 3 | 7.89 | mm | 0.158 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.60101), `ih_2` (calculated 7.05062): the printed height
  is that without distortion.
- **Doubtful value** `bf_3` (calculated 8.87177): printed BF 8.91 is the spacing sum; paraxial focus
  is 8.872.
