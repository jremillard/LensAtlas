# Zoom lens, 13 elements, 18.59 to 45 mm, f/3.59 to 5.95

- lens: US8760771B2/example-2
- source: US8760771B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.59 to 45
- f_number: 3.59 to 5.95
- half_field_deg: 36.31 to 16.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and one aspheric surface. The focal length is 18.59 to 45 mm at f/3.59
to 5.95, with a half field of 36.31 to 16.89 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d12 | d14 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.59 | 3.59 | 36.31 | 23.35 | 3.02 | 1.88 | 4.27 | 35.698088 |
| 2 | 24 | 4.06 | 29.65 | 15.6 | 3.73 | 1.16 | 3.24 | 42.76888 |
| 3 | 45 | 5.95 | 16.89 | 2.1 | 3.73 | 1.17 | 1.3 | 68.320329 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | air |  |
| 2 | 57.445 | 4.55 | 1.60311 / 60.6 | element 1 |
| 3 | 219.037 | 0.5 | air |  |
| 4 | 36.443 | 1.45 | 1.83481 / 42.7 | element 2 |
| 5 | 14.175 | 7.58 | air |  |
| 6 | -619.065 | 1.2 | 1.7725 / 49.6 | element 3 |
| 7 | 25.691 | 3.98 | air |  |
| 8 | 23.423 | 4.9 | 1.80518 / 25.4 | element 4 |
| 9 | 200.752 | 1.1 | 1.804 / 46.6 | element 5 |
| 10 | 41.851 | d10 | air |  |
| 11 | -229.585 | 1.73 | 1.60311 / 60.6 | element 6 |
| 12 | -34.65 | d12 | air |  |
| 13 | -32.574 | 0.7 | 1.834 / 37.2 | element 7 |
| 14 | -276.813 | d14 | air |  |
| 15 | 28.173 | 3.13 | 1.63854 / 55.4 | element 8 |
| 16 | -53.605 | 1.04 | air |  |
| 17 | infinity | 3.3 | air | stop |
| 18 | 22.851 | 4.24 | 1.60311 / 60.6 | element 9 |
| 19 | -21.794 | 0.75 | 1.85026 / 32.3 | element 10 |
| 20 | -162.935 | 2.71 | air |  |
| 21 | -40.305 | 0.7 | 1.7495 / 35.3 | element 11 |
| 22 | 15.099 | 1.99 | 1.84666 / 23.8 | element 12 |
| 23 | 25.535 | d23 | air |  |
| 24 | 103.888 | 3.69 | 1.58313 / 59.4 | element 13, asphere |
| 25 | -22.955 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 24 | 0 | -2.73707E-05 | -2.63537E-08 | 1.01748E-09 | -1.40793E-11 | -1.53554E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.59 | mm | 0.0744 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.7 | mm | 0.143 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.31 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.77 | mm | 0.171 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 29.65 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 45 | mm | 0.18 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 68.38 | mm | 0.274 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 16.89 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 13.2709): the printed height is that without distortion.
