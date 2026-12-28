# Zoom lens, 11 elements, 3.58 to 28.78 mm, f/1.65 to 4

- lens: US10310240B2/data-4
- source: US10310240B2
- example: Numerical Data 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.58 to 28.78
- f_number: 1.65 to 4
- half_field_deg: 54 to 8.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 7 aspheric surfaces. The focal length is 3.58 to 28.78
mm at f/1.65 to 4, with a half field of 54 to 8.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 3.58 | 1.65 | 54 | 0.6 | 43.47 | 1.61 | 2.43 |
| 2 | 12.94 | 2.49 | 18.1 | 21.56 | 10.89 | 4.37 | 11.27 |
| 3 | 28.78 | 4 | 8.65 | 11.61 | 1.89 | 7.39 | 27.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.372 | 4.3 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 195.075 | d2 | air | asphere |
| 3 | 31.07 | 1.3 | 2.001 / 29.1 | element 2 |
| 4 | 12.816 | 6.5 | air |  |
| 5 | 55.837 | 0.95 | 1.83481 / 42.7 | element 3 |
| 6 | 17.607 | 4.19 | air |  |
| 7 | -53.938 | 0.8 | 1.59522 / 67.7 | element 4 |
| 8 | 17.381 | 2.73 | 1.95906 / 17.5 | element 5 |
| 9 | 46.379 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 13.534 | 3.6 | 1.4971 / 81.6 | element 6, asphere |
| 12 | -75.582 | 6.63 | air | asphere |
| 13 | 18.37 | 0.5 | 2.00069 / 25.5 | element 7 |
| 14 | 10.623 | 5.11 | 1.4971 / 81.6 | element 8 |
| 15 | -34.783 | 0.15 | air | asphere |
| 16 | 10.813 | 2.54 | 1.60311 / 60.6 | element 9 |
| 17 | 28.486 | d17 | air |  |
| 18 | 47.77 | 0.5 | 1.76802 / 49.2 | element 10, asphere |
| 19 | 7.428 | d19 | air | asphere |
| 20 | 39.411 | 2.12 | 1.59522 / 67.7 | element 11 |
| 21 | -16.844 | 3.54 | air |  |
| 22 | infinity | 1.99 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.69717 | 5.29542E-06 | -8.48213E-09 | 1.08032E-11 | -1.94115E-15 |
| 2 | 0 | 5.40434E-06 | -1.45891E-08 | 2.47254E-11 | -1.41142E-14 |
| 11 | -0.353765 | -2.67039E-05 | -8.76502E-08 | -8.97303E-10 | -9.98922E-12 |
| 12 | 0 | 2.30996E-05 | -1.45948E-08 | -2.45838E-09 | 0 |
| 15 | -3.75337 | -5.86132E-06 | -5.87535E-09 | 3.06371E-09 | -3.20509E-11 |
| 18 | -35.5459 | -3.74925E-05 | -2.05436E-06 | 7.41421E-10 | 9.77184E-10 |
| 19 | 0 | 1.27535E-04 | -1.23364E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.58 | mm | 0.0143 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.35 | mm | 0.0214 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 54.0 deg, position 1 | 4.3 | mm | 0.086 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 12.94 | mm | 0.0518 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.35 | mm | 0.0214 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.1 deg, position 2 | 4.3 | mm | 0.086 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 28.78 | mm | 0.115 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.35 | mm | 0.0214 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.65 deg, position 3 | 4.3 | mm | 0.086 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `bf_2` (calculated 5.37171), `bf_3` (calculated 5.42644): the patent prints
  one BF for all zoom positions; the rounded table spaces and radii move the paraxial focus by up to
  0.08 mm.
