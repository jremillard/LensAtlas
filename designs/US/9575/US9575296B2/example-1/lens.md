# Zoom lens, 9 elements, 2.84 to 6.54 mm, f/1.24 to 1.79

- lens: US9575296B2/example-1
- source: US9575296B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.84 to 6.54
- f_number: 1.24 to 1.79
- half_field_deg: 46.57 to 24.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device including
the same". It has 9 elements and 3 aspheric surfaces. The focal length is 2.84 to 6.54 mm at f/1.24
to 1.79, with a half field of 46.57 to 24.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d8 | d17 |
|---|---|---|---|---|---|---|
| 1 | 2.84 | 1.24 | 46.57 | 16.6 | 3.68 | 2.68 |
| 2 | 4.32 | 1.46 | 34.78 | 8.22 | 2.27 | 4.09 |
| 3 | 6.54 | 1.79 | 24.65 | 3.97 | 0.15 | 6.21 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.569 | 0.9 | 2.001 / 29.1 | element 1 |
| 2 | 7.348 | 7.15 | air |  |
| 3 | -21.372 | 0.6 | 1.83481 / 42.7 | element 2 |
| 4 | 201.467 | 0.15 | air |  |
| 5 | 38.561 | 0.6 | 1.713 / 53.9 | element 3 |
| 6 | 14.235 | 2.7 | 1.94595 / 18 | element 4 |
| 7 | 72.218 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 11.292 | 2.5 | 1.58313 / 59.4 | element 5, asphere |
| 10 | -46.529 | 0.15 | air | asphere |
| 11 | 12.168 | 4.1 | 1.456 / 90.3 | element 6 |
| 12 | -9.11 | 0.15 | air |  |
| 13 | 12.888 | 0.6 | 1.80809 / 22.8 | element 7 |
| 14 | 4.905 | 1.34 | air |  |
| 15 | 8.576 | 3.12 | 1.85135 / 40.1 | element 8, asphere |
| 16 | -6.839 | 0.7 | 1.6727 / 32.1 | element 9 |
| 17 | 9.737 | d17 | air |  |
| 18 | infinity | 2 | 1.52 / 61.4 |  |
| 19 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0.686073 | -3.0475E-04 | -1.59282E-06 | 2.20598E-07 | -1.37235E-08 |
| 10 | -114.143 | 2.71603E-04 | 9.84372E-06 | 7.07373E-08 | -6.77491E-09 |
| 15 | 1.61114 | -3.13703E-04 | 5.60899E-07 | -5.19513E-07 | 2.40838E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.84 | mm | 0.0114 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.49 | mm | 0.018 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.57 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 4.32 | mm | 0.0173 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.91 | mm | 0.0236 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 34.78 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 6.54 | mm | 0.0262 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.02 | mm | 0.0321 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 24.65 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.21845), `ih_2` (calculated 2.60806), `ih_3` (calculated
  2.84074): the printed height is that without distortion.
