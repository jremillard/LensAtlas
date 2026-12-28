# Zoom lens, 6 elements, 6.45 to 18.38 mm, f/3.47 to 5.76

- lens: US8208205B2/embodiment-5
- source: US8208205B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.45 to 18.38
- f_number: 3.47 to 5.76
- half_field_deg: 31.03 to 11.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 6 elements and 4 aspheric surfaces. The focal length is 6.45 to 18.38 mm at f/3.47
to 5.76, with a half field of 31.03 to 11.92 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 6.45 | 3.47 | 31.03 | 12.65 | 8.47 | 0.770499 |
| 2 | 12.42 | 4.61 | 17.35 | 3.48 | 12.75 | 0.784112 |
| 3 | 18.38 | 5.76 | 11.92 | 0.26 | 17.04 | 0.793842 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -37.703 | 0.6 | 1.919 / 35.8 | element 1 |
| 2 | 7.285 | 0.17 | 1.52421 / 51.4 | element 2 |
| 3 | 7.285 | 1.35 | air | asphere |
| 4 | 11.616 | 1.3 | 2.0196 / 21.5 | element 3 |
| 5 | 40.523 | d5 | air |  |
| 6 | 4.821 | 1.9 | 1.80139 / 45.5 | element 4, stop, asphere |
| 7 | -19.121 | 0.11 | air | asphere |
| 8 | -177.727 | 0.9 | 1.84666 / 23.8 | element 5 |
| 9 | 5.422 | 0.77 | air | asphere |
| 10 | -7.222 | 0.7 | 1.59201 / 67 | element 6 |
| 11 | -5.131 | d11 | air |  |
| 12 | infinity | 1.94 | 1.51633 / 64.1 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.299139 | -2.09906E-04 | -1.14452E-06 | -4.24186E-08 | -1.01305E-09 |
| 6 | -0.0354293 | 2.52651E-04 | 3.28482E-05 | 3.35529E-06 | -1.99174E-09 |
| 7 | 0 | 2.05945E-03 | 0 | 0 | 0 |
| 9 | -0.663664 | 1.38879E-03 | 1.27948E-04 | 1.06421E-05 | 1.79907E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.74 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.03 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 12.42 | mm | 0.0497 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.74 | mm | 0.00621 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.35 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 18.38 | mm | 0.0735 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.74 | mm | 0.00919 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.92 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
- **Doubtful values** `bf_1` (calculated 0.770499), `bf_2` (calculated 0.784112), `bf_3` (calculated
  0.793842): printed BF 0.74; the rounded table's paraxial focus is 0.77-0.79.
- **Doubtful value** `ih_1` (calculated 3.40199): the printed height is that without distortion.
