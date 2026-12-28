# Zoom lens, 8 elements, 18.2 to 52.1 mm, f/3.61 to 7

- lens: US9097880B2/example-2
- source: US9097880B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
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
the same". It has 8 elements and 4 aspheric surfaces. The focal length is 18.2 to 52.1 mm at f/3.61
to 7, with a half field of 36.77 to 14.63 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d5 | d13 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.2 | 3.61 | 36.77 | 21.61 | -0.16 | 9.92 | 2 | 7.91 | 0.493464 |
| 2 | 35.24 | 5.29 | 21.1 | 7.08 | -0.69 | 10.96 | 2 | 17.27 | 0.497598 |
| 3 | 52.1 | 7 | 14.63 | 2.66 | -1.21 | 11.07 | 1.95 | 27.62 | 0.485321 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 335.246 | 2 | 1.85135 / 40.1 | element 1 |
| 2 | 13.76 | 3.21 | air | asphere |
| 3 | 17.153 | 2.7 | 1.92286 / 20.9 | element 2 |
| 4 | 28.292 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 10.457 | 3.5 | 1.58313 / 59.4 | element 3, asphere |
| 7 | 40.325 | 0.36 | air |  |
| 8 | 19.255 | 1.8 | 1.60311 / 60.6 | element 4 |
| 9 | 228.119 | 0.93 | air |  |
| 10 | -19.704 | 1.1 | 1.84666 / 23.8 | element 5 |
| 11 | 201.902 | 0.89 | air |  |
| 12 | 127.08 | 1.7 | 1.55332 / 71.7 | element 6 |
| 13 | -24.283 | d13 | air | asphere |
| 14 | -235.335 | 1.8 | 1.80518 / 25.4 | element 7 |
| 15 | -32.191 | d15 | air |  |
| 16 | -13.421 | 1.2 | 1.76802 / 49.2 | element 8 |
| 17 | -54.777 | d17 | air | asphere |
| 18 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.489598 | 2.05544E-05 | 8.29112E-08 | 1.9655E-10 | 1.815E-14 |
| 6 | -0.681908 | 1.00935E-04 | 1.41205E-06 | -6.67307E-09 | 5.14516E-10 |
| 13 | 0 | 2.4889E-04 | 1.5284E-06 | 8.21576E-08 | 0 |
| 17 | 0 | -1.29737E-05 | -9.39646E-09 | -7.15201E-10 | 8.18626E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.2 | mm | 0.0728 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.77 deg, position 1 | 13.6 | mm | 0.272 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 35.24 | mm | 0.141 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.1 deg, position 2 | 13.6 | mm | 0.272 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 52.1 | mm | 0.208 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.63 deg, position 3 | 13.6 | mm | 0.272 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 11.7956): the printed height is that without distortion.
