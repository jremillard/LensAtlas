# Zoom lens, 6 elements, 4.63 to 17.87 mm, f/2.86 to 5.96

- lens: US8514497B2/example-4
- source: US8514497B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 17.87
- f_number: 2.86 to 5.96
- half_field_deg: 39.93 to 12.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 6 elements and 2 aspheric surfaces. The focal length is 4.63 to 17.87 mm at f/2.86
to 5.96, with a half field of 39.93 to 12.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 2.86 | 39.93 | 11.9 | 4.33 | 2.71 | 1.01046 |
| 2 | 11.34 | 4.43 | 18.87 | 2.68 | 11.1 | 2.98 | 1.022113 |
| 3 | 17.87 | 5.96 | 12.23 | 0.35 | 17.86 | 3.25 | 1.059561 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.111 | 1.05 | 1.91082 / 35.3 | element 1 |
| 2 | 4.938 | 1.4 | air | asphere |
| 3 | 7.301 | 1.44 | 2.10225 / 16.8 | element 2 |
| 4 | 11.655 | d4 | air |  |
| 5 | 3.781 | 1.75 | 1.85135 / 40.1 | element 3, asphere |
| 6 | 11.461 | 0.5 | 1.92286 / 20.9 | element 4 |
| 7 | 3.303 | 0.65 | air |  |
| 8 | 9.556 | 1.02 | 1.7725 / 49.6 | element 5 |
| 9 | -16.295 | d9 | air |  |
| 10 | 24.649 | 1.34 | 1.60311 / 60.6 | element 6 |
| 11 | -35.341 | d11 | air |  |
| 12 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.01391 | 6.34824E-04 | 9.99188E-06 | -3.14694E-07 | 1.08762E-08 |
| 5 | -0.843192 | 1.12661E-03 | 4.84084E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.93 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 11.34 | mm | 0.0454 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.87 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 17.87 | mm | 0.0715 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.23 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (no ray gets through): no ray gets through at this field.
- **Doubtful value** `bf_3` (calculated 1.05956): BF printed as one rounded constant for all zoom
  positions; paraxial focus of the printed table is 1.0596 (1.00 printed).
