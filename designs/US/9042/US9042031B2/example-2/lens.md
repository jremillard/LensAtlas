# Zoom lens, 13 elements, 5 to 60 mm, f/3.03 to 5.74

- lens: US9042031B2/example-2
- source: US9042031B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 60
- f_number: 3.03 to 5.74
- half_field_deg: 34.29 to 3.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and 4 aspheric surfaces. The focal length is 5 to 60 mm at f/3.03 to
5.74, with a half field of 34.29 to 3.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d21 | d23 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 3.03 | 34.29 | 0.92 | 5.87 | 19.68 | 4.27 | 5.31 | 5.81 | 0.498896 |
| 2 | 21.13 | 4.8 | 10.39 | 10.89 | 1.81 | 4.25 | 19.69 | 4.21 | 6.91 | 0.513101 |
| 3 | 60 | 5.74 | 3.7 | 19.42 | 0.8 | 0.4 | 23.55 | 7.97 | 3.15 | 0.485224 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.494 | 1.1 | 1.84666 / 23.8 | element 1 |
| 2 | 21.159 | 3.6 | 1.48749 / 70.2 | element 2 |
| 3 | 150.416 | 0.1 | air |  |
| 4 | 25.465 | 2.2 | 1.7725 / 49.6 | element 3 |
| 5 | 155.076 | d5 | air |  |
| 6 | -90.487 | 1.05 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 6.318 | 3.93 | air | asphere |
| 8 | -11.9 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | -102.709 | 0.1 | air |  |
| 10 | 32.503 | 1.6 | 1.94595 / 18 | element 6 |
| 11 | -30.67 | d11 | air |  |
| 12 | infinity | 8.5 | 1.834 / 37.2 |  |
| 13 | infinity | d13 | air |  |
| 14 | 9.635 | 2.3 | 1.55332 / 71.7 | element 7, asphere |
| 15 | -65.191 | 1 | air | asphere |
| 16 | infinity | 1 | air | stop |
| 17 | 10.943 | 0.6 | 1.84666 / 23.8 | element 8 |
| 18 | 7.785 | 1.06 | air |  |
| 19 | -1787.869 | 2.1 | 1.48749 / 70.2 | element 9 |
| 20 | -7.785 | 0.6 | 1.883 / 40.8 | element 10 |
| 21 | -12.079 | d21 | air |  |
| 22 | -54.003 | 0.7 | 1.48749 / 70.2 | element 11 |
| 23 | 59.655 | d23 | air |  |
| 24 | 14.383 | 2.4 | 1.51633 / 64.1 | element 12 |
| 25 | -24.673 | 0.7 | 1.84666 / 23.8 | element 13 |
| 26 | -51.61 | d26 | air |  |
| 27 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 28 | infinity | 1.6 | air |  |
| 29 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -584.572 | 5.80292E-06 | 0 | 0 |
| 7 | -0.206745 | 2.32185E-05 | 0 | 0 |
| 14 | -1.48996 | 1.03367E-04 | 8.33874E-07 | -1.69131E-08 |
| 15 | 22.795 | 5.55581E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.29 deg, position 1 | 3.41 | mm | 0.0682 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 21.13 | mm | 0.0845 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.39 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.7 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.05273): the printed height is that without distortion.
