# Zoom lens, 8 elements, 18.2 to 52.1 mm, f/3.61 to 7

- lens: US9097880B2/example-3
- source: US9097880B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.2 to 52.1
- f_number: 3.61 to 7
- half_field_deg: 36.77 to 14.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 8 elements and 5 aspheric surfaces. The focal length is 18.2 to 52.1 mm at f/3.61
to 7, with a half field of 36.77 to 14.63 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 18.2 | 3.61 | 36.77 | 23.2 | 7.94 | 7.51 | 0.49279 |
| 2 | 35.31 | 5.31 | 21.07 | 6.4 | 7.6 | 17.37 | 0.523851 |
| 3 | 52.1 | 7 | 14.63 | 0.7 | 7.29 | 27.21 | 0.524755 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -941.504 | 2.1 | 1.85135 / 40.1 | element 1 |
| 2 | 16.681 | 2.96 | air | asphere |
| 3 | 19.114 | 2.9 | 1.92286 / 20.9 | element 2 |
| 4 | 32.192 | d4 | air |  |
| 5 | 10.682 | 3.6 | 1.58313 / 59.4 | element 3, asphere |
| 6 | -358.259 | 0.36 | air | asphere |
| 7 | 25.252 | 1.6 | 1.48749 / 70.2 | element 4 |
| 8 | 129.775 | 1.2 | 1.80809 / 22.8 | element 5 |
| 9 | 16.42 | 1.18 | air |  |
| 10 | -55.945 | 1.5 | 1.55332 / 71.7 | element 6 |
| 11 | -15.97 | 0.99 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | -22.687 | 1.8 | 1.80518 / 25.4 | element 7 |
| 14 | -13.868 | 1.75 | air |  |
| 15 | -10.179 | 1.2 | 1.76802 / 49.2 | element 8 |
| 16 | -35.476 | d16 | air | asphere |
| 17 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 2.85663E-06 | -6.42586E-09 | -1.34037E-11 | -2.33517E-13 |
| 5 | 0 | -6.78016E-05 | -2.39198E-06 | 9.66286E-09 | -2.78029E-09 |
| 6 | 0 | 6.44369E-07 | -2.42536E-06 | -1.35785E-07 | 0 |
| 11 | 0 | 1.37313E-04 | 2.61315E-06 | 9.51658E-08 | 0 |
| 16 | 0 | -2.87189E-05 | 1.45191E-08 | -1.30367E-09 | 4.1317E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.2 | mm | 0.0728 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.77 deg, position 1 | 13.6 | mm | 0.272 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 35.31 | mm | 0.141 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.07 deg, position 2 | 13.6 | mm | 0.272 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 52.1 | mm | 0.208 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.63 deg, position 3 | 13.6 | mm | 0.272 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 11.7021): the printed height is that without distortion.
