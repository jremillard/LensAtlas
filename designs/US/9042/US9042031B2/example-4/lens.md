# Zoom lens, 13 elements, 5.12 to 74.72 mm, f/3.25 to 5.72

- lens: US9042031B2/example-4
- source: US9042031B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.12 to 74.72
- f_number: 3.25 to 5.72
- half_field_deg: 33.64 to 2.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and 4 aspheric surfaces. The focal length is 5.12 to 74.72 mm at
f/3.25 to 5.72, with a half field of 33.64 to 2.97 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d23 | d25 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 3.25 | 33.64 | 0.64 | 5 | 16.44 | 0.95 | 11.81 | 6.22 | 0.505156 |
| 2 | 17.36 | 4.59 | 12.58 | 9.44 | 2.04 | 4.96 | 12.43 | 8.93 | 9.1 | 0.511195 |
| 3 | 74.72 | 5.72 | 2.97 | 20.64 | 1 | 0.5 | 16.89 | 13.41 | 4.62 | 0.506075 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.596 | 1.1 | 1.84666 / 23.8 | element 1 |
| 2 | 23.031 | 3.5 | 1.497 / 81.5 | element 2 |
| 3 | 625.806 | 0.1 | air |  |
| 4 | 25.649 | 2.2 | 1.7725 / 49.6 | element 3 |
| 5 | 115.465 | d5 | air |  |
| 6 | 105.096 | 1.05 | 1.864 / 40.6 | element 4, asphere |
| 7 | 6.071 | 3.5 | air | asphere |
| 8 | -11.502 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 84.927 | 0.1 | air |  |
| 10 | 21.649 | 1.8 | 1.94595 / 18 | element 6 |
| 11 | -29.617 | d11 | air |  |
| 12 | infinity | 7.5 | 1.834 / 37.2 |  |
| 13 | infinity | 0.8 | air |  |
| 14 | -18.249 | 0.6 | 1.883 / 40.8 | element 7 |
| 15 | -28.718 | d15 | air |  |
| 16 | 9.863 | 2.3 | 1.55332 / 71.7 | element 8, asphere |
| 17 | -36.227 | 1 | air | asphere |
| 18 | infinity | 1 | air | stop |
| 19 | 10.797 | 0.6 | 1.84666 / 23.8 | element 9 |
| 20 | 7.747 | 1.3 | air |  |
| 21 | 78.337 | 2.1 | 1.48749 / 70.2 | element 10 |
| 22 | -9.415 | 0.6 | 1.83481 / 42.7 | element 11 |
| 23 | -13.771 | d23 | air |  |
| 24 | 142.265 | 0.7 | 1.91082 / 35.3 | element 12 |
| 25 | 30.646 | d25 | air |  |
| 26 | 15.005 | 2 | 1.48749 / 70.2 | element 13 |
| 27 | -65.156 | d27 | air |  |
| 28 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 29 | infinity | 1.6 | air |  |
| 30 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -10.1105 | -3.26513E-05 | 0 | 0 |
| 7 | -0.155025 | -1.81949E-05 | 0 | 0 |
| 16 | -1.59635 | 1.11561E-04 | 1.67477E-07 | -2.76827E-09 |
| 17 | 15.059 | 1.46714E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.64 deg, position 1 | 3.41 | mm | 0.0682 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 17.36 | mm | 0.0694 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.58 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 74.72 | mm | 0.299 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.97 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.0547): the printed height is that without distortion.
