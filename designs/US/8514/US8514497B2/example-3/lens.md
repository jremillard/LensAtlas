# Zoom lens, 7 elements, 4.43 to 21.4 mm, f/2.88 to 6.18

- lens: US8514497B2/example-3
- source: US8514497B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 21.4
- f_number: 2.88 to 6.18
- half_field_deg: 41.18 to 10.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 7 elements and 4 aspheric surfaces. The focal length is 4.43 to 21.4 mm at f/2.88
to 6.18, with a half field of 41.18 to 10.26 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 2.88 | 41.18 | 12.89 | 2.75 | 3.05 | 1.009085 |
| 2 | 12.99 | 4.33 | 16.61 | 2.33 | 11.89 | 3.26 | 1.036211 |
| 3 | 21.4 | 6.18 | 10.26 | 0.18 | 21.03 | 3.47 | 1.089987 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -178.613 | 1.05 | 1.985 / 29.1 | element 1, asphere |
| 2 | 5.772 | 1.65 | air | asphere |
| 3 | 10.309 | 1.52 | 2.194 / 14.6 | element 2 |
| 4 | 20.335 | d4 | air |  |
| 5 | 5.42 | 1.47 | 1.85135 / 40.1 | element 3, asphere |
| 6 | 36.506 | 0.2 | air |  |
| 7 | 5.766 | 1.05 | 1.59201 / 67 | element 4 |
| 8 | -116.735 | 0.4 | 1.80518 / 25.4 | element 5 |
| 9 | 3.635 | 0.82 | air |  |
| 10 | 54.983 | 0.97 | 1.72916 / 54.7 | element 6 |
| 11 | -14.049 | 0.5 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -400.624 | 1.41 | 1.6968 / 55.5 | element 7, asphere |
| 14 | -18.47 | d14 | air |  |
| 15 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.65184E-05 | -1.21487E-06 | -3.18748E-09 | 0 |
| 2 | -0.700756 | 2.62039E-05 | 3.49027E-06 | -2.61856E-07 | 1.51007E-09 |
| 5 | -0.284282 | -2.69892E-04 | 1.85259E-06 | -8.89015E-07 | 6.29859E-08 |
| 13 | -15878.1 | -1.79084E-04 | 1.75362E-05 | -1.11533E-06 | 2.74547E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.18 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 12.99 | mm | 0.052 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.61 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 21.4 | mm | 0.0856 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.26 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.2665): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 1.08999): BF printed as one rounded constant for all zoom
  positions; paraxial focus of the printed table is 1.0900 (1.00 printed).
