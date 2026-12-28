# Zoom lens, 5 elements, 5.15 to 14.61 mm, f/3.2 to 5.76

- lens: US8208205B2/embodiment-7
- source: US8208205B2
- example: Numerical Embodiment 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 14.61
- f_number: 3.2 to 5.76
- half_field_deg: 36.99 to 14.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 5 elements and 5 aspheric surfaces. The focal length is 5.15 to 14.61 mm at f/3.2
to 5.76, with a half field of 36.99 to 14.87 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 5.15 | 3.2 | 36.99 | 10.34 | 8.6 | 0.99833 |
| 2 | 9.88 | 4.47 | 21.44 | 3.44 | 12.68 | 1.000593 |
| 3 | 14.61 | 5.76 | 14.87 | 1 | 16.77 | 1.006109 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -123.12 | 1 | 1.864 / 40.6 | element 1 |
| 2 | 4.844 | 1.6 | air | asphere |
| 3 | 10.481 | 1.5 | 2.0196 / 21.5 | element 2, asphere |
| 4 | 28.36 | d4 | air |  |
| 5 | 4.77 | 1.2 | 1.55332 / 71.7 | element 3, stop, asphere |
| 6 | 8.968 | 0.1 | air | asphere |
| 7 | 7.476 | 1.2 | 1.59201 / 67 | element 4 |
| 8 | -6.99 | 0.1 | air |  |
| 9 | 43.381 | 0.5 | 1.7552 / 27.5 | element 5 |
| 10 | 6.181 | d10 | air | asphere |
| 11 | infinity | 1 | 1.51633 / 64.1 |  |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.253301 | 9.92721E-05 | 5.19371E-05 | -5.81921E-06 | 1.07282E-07 |
| 3 | 0 | 3.41177E-04 | 1.35873E-05 | -1.29493E-06 | 2.3739E-08 |
| 5 | 0 | -5.67773E-03 | -5.52175E-04 | -2.99405E-05 | -6.66912E-06 |
| 6 | 0 | -7.61783E-03 | -5.14016E-04 | 0 | 0 |
| 10 | 0 | 5.43558E-03 | 4.75192E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.99 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 9.88 | mm | 0.0395 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.44 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 14.61 | mm | 0.0584 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.87 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
- **Doubtful values** `ih_1` (calculated 3.29886), `ih_2` (calculated 3.74792): the printed height
  is that without distortion.
