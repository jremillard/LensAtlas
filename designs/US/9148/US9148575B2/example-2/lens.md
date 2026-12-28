# Zoom lens, 8 elements, 2.22 to 9.99 mm, f/1.43 to 2.8

- lens: US9148575B2/example-2
- source: US9148575B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.22 to 9.99
- f_number: 1.43 to 2.8
- half_field_deg: 41.6 to 9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 4 aspheric surfaces. The focal length is 2.22 to 9.99 mm
at f/1.43 to 2.8, with a half field of 41.6 to 9 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 2.22 | 1.43 | 41.6 | 14 | 1.5 | 1.43 | 0.486727 |
| 2 | 4.99 | 1.92 | 18 | 4.4 | 1.58 | 4.33 | 0.49023 |
| 3 | 9.99 | 2.8 | 9 | 0.4 | 2.06 | 8.92 | 0.49805 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.105 | 0.45 | 1.883 / 40.8 | element 1 |
| 2 | 4.324 | 2.66 | air |  |
| 3 | -10.868 | 0.45 | 1.713 / 53.9 | element 2 |
| 4 | 21.452 | 0.15 | air |  |
| 5 | 13.18 | 0.91 | 1.95906 / 17.5 | element 3 |
| 6 | 74.58 | d6 | air |  |
| 7 | infinity | 0.15 | air | stop |
| 8 | 6.441 | 1.88 | 1.651 / 56.2 | element 4 |
| 9 | 39.955 | 0.15 | air |  |
| 10 | 5.474 | 2.7 | 1.497 / 81.5 | element 5 |
| 11 | -8.868 | 0.4 | 1.90366 / 31.3 | element 6 |
| 12 | 6.816 | 0.79 | air |  |
| 13 | 4 | 2.5 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -8.842 | d14 | air | asphere |
| 15 | -11.359 | 0.5 | 1.5311 / 56 | element 8, asphere |
| 16 | 27.326 | d16 | air | asphere |
| 17 | infinity | 0.6 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -2.62171E-03 | -1.11145E-04 | -4.67554E-06 | 2.19677E-07 |
| 14 | 0 | 1.16177E-03 | -1.88087E-04 | 1.35738E-05 | 0 |
| 15 | 18.4011 | -9.11143E-03 | 1.36723E-03 | -7.12965E-06 | 0 |
| 16 | 0 | -8.15666E-03 | 1.78403E-03 | -1.0165E-04 | -3.23662E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.22 | mm | 0.00888 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.6 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 4.99 | mm | 0.02 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.49 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.0 deg, position 2 | 1.58 | mm | 0.0316 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 9.99 | mm | 0.04 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.49 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.0 deg, position 3 | 1.58 | mm | 0.0316 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_3` (calculated 0.49805): BF is printed as one value 0.49 for all positions;
  the table gives 0.498 at telephoto.
