# Zoom lens, 8 elements, 9.05 to 25.91 mm, f/2.06 to 5

- lens: US9804371B2/embodiment-4
- source: US9804371B2
- example: Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.05 to 25.91
- f_number: 2.06 to 5
- half_field_deg: 36.06 to 16.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 5 aspheric surfaces. The focal length is 9.05 to 25.91 mm
at f/2.06 to 5, with a half field of 36.06 to 16.96 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d6 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 9.05 | 2.06 | 36.06 | 16.79 | 0 | 6.39 | 4.9 |
| 2 | 12.8 | 3.85 | 31.68 | 9.89 | 0.48 | 11.52 | 4.41 |
| 3 | 25.91 | 5 | 16.96 | 1.53 | 0.79 | 27.45 | 3.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -92.344 | 1 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 10.23 | 2.6 | air | asphere |
| 3 | 16.137 | 1.99 | 1.92286 / 18.9 | element 2 |
| 4 | 36.597 | d4 | air |  |
| 5 | infinity | 0 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | 10.512 | 2.51 | 1.85135 / 40.1 | element 3, asphere |
| 8 | 232.874 | 0.2 | air | asphere |
| 9 | 13.099 | 2.4 | 1.883 / 40.8 | element 4 |
| 10 | -27.218 | 0.45 | 1.85478 / 24.8 | element 5 |
| 11 | 6.613 | 1.94 | air |  |
| 12 | -20.672 | 0.45 | 1.64769 / 33.8 | element 6 |
| 13 | 27.508 | 1.74 | 1.883 / 40.8 | element 7 |
| 14 | -19.101 | 0.3 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 48.028 | 3.31 | 1.59201 / 67 | element 8 |
| 17 | -23.529 | d17 | air | asphere |
| 18 | infinity | 1.09 | 1.51633 / 64.1 |  |
| 19 | infinity | 1.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -3.96667E-05 | 1.38945E-06 | -2.2121E-08 | 1.59528E-10 | -4.14457E-13 |
| 2 | -0.248142 | -1.00299E-04 | 1.047E-06 | -7.61672E-09 | -2.87648E-10 | 2.99918E-12 |
| 7 | -0.00651433 | -7.75901E-05 | -1.08599E-07 | 7.39574E-09 | 0 | 0 |
| 8 | 0 | 3.61303E-05 | 6.7917E-07 | 0 | 0 | 0 |
| 17 | 0 | 7.38289E-05 | -4.57132E-07 | 1.7155E-09 | 5.25214E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.05 | mm | 0.0362 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.27 | mm | 0.0291 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 12.8 | mm | 0.0512 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.78 | mm | 0.0271 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 25.91 | mm | 0.104 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.55 | mm | 0.0222 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
