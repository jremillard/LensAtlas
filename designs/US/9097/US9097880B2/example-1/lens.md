# Zoom lens, 7 elements, 18.2 to 46.35 mm, f/3.61 to 6.47

- lens: US9097880B2/example-1
- source: US9097880B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.2 to 46.35
- f_number: 3.61 to 6.47
- half_field_deg: 36.83 to 16.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 7 elements and 4 aspheric surfaces. The focal length is 18.2 to 46.35 mm at f/3.61
to 6.47, with a half field of 36.83 to 16.39 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d5 | d11 | d15 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.2 | 3.61 | 36.83 | 20.69 | 1.77 | 10.74 | 8.38 | 0.490014 |
| 2 | 32.56 | 5.04 | 22.71 | 7.19 | 1.09 | 10.86 | 16.68 | 0.48413 |
| 3 | 46.35 | 6.47 | 16.39 | 2.83 | 0.42 | 10.23 | 25.72 | 0.463472 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 630.93 | 2 | 1.85135 / 40.1 | element 1 |
| 2 | 14.274 | 2.71 | air | asphere |
| 3 | 16.615 | 2.7 | 1.92286 / 20.9 | element 2 |
| 4 | 28.019 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 9.988 | 2.8 | 1.59201 / 67 | element 3, asphere |
| 7 | 57.271 | 0.86 | air | asphere |
| 8 | 18.862 | 0.9 | 1.84666 / 23.8 | element 4 |
| 9 | 9.964 | 0.76 | air |  |
| 10 | 19.817 | 1.7 | 1.55332 / 71.7 | element 5 |
| 11 | -40.328 | d11 | air |  |
| 12 | -133.988 | 1.8 | 1.80518 / 25.4 | element 6 |
| 13 | -24.167 | 2.15 | air |  |
| 14 | -12.621 | 1.1 | 1.80139 / 45.5 | element 7, asphere |
| 15 | -70.306 | d15 | air |  |
| 16 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.05597E-06 | 1.25558E-07 | -1.50164E-09 | 6.60752E-12 |
| 6 | 0 | -7.49169E-05 | -3.83056E-07 | -5.11542E-09 | 0 |
| 7 | 0 | 9.58427E-06 | 0 | 0 | 0 |
| 14 | 0 | -6.87375E-06 | -1.8728E-07 | 2.83233E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.2 | mm | 0.0728 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.83 deg, position 1 | 13.63 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 32.56 | mm | 0.13 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.71 deg, position 2 | 13.63 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 46.35 | mm | 0.185 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 16.39 deg, position 3 | 13.63 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 11.7105): the printed height is that without distortion.
