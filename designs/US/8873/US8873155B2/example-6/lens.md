# Zoom lens, 13 elements, 4.62 to 46.2 mm, f/1.85 to 3.3

- lens: US8873155B2/example-6
- source: US8873155B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.62 to 46.2
- f_number: 1.85 to 3.3
- half_field_deg: 38.85 to 4.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and 2 aspheric surfaces. The focal length is 4.62 to 46.2 mm at f/1.85
to 3.3, with a half field of 38.85 to 4.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.62 | 1.85 | 38.85 | 1.03 | 14.98 | 1.65 | 2.46 | 5.75 |
| 2 | 14.88 | 2.47 | 13.8 | 9.39 | 3.59 | 3.03 | 4.52 | 10.48 |
| 3 | 46.2 | 3.3 | 4.45 | 18.46 | 0.8 | 5.82 | 11.91 | 4.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.941 | 0.7 | 1.84666 / 23.9 | element 1 |
| 2 | 21.494 | 3 | 1.497 / 81.5 | element 2 |
| 3 | 389.497 | 0.13 | air |  |
| 4 | 25.287 | 2 | 1.6968 / 55.5 | element 3 |
| 5 | 105.488 | d5 | air |  |
| 6 | -160.176 | 0.4 | 1.91082 / 35.3 | element 4 |
| 7 | 6.231 | 2.61 | air |  |
| 8 | -12.525 | 0.4 | 1.804 / 46.6 | element 5 |
| 9 | 38.481 | 0.36 | air |  |
| 10 | 22.729 | 1.35 | 1.95906 / 17.5 | element 6 |
| 11 | -37.936 | d11 | air |  |
| 12 | 9.983 | 1.81 | 1.80139 / 45.5 | element 7, asphere |
| 13 | -315.23 | 0.92 | air |  |
| 14 | infinity | 0.95 | air | stop |
| 15 | 18.601 | 1.28 | 1.437 / 95.1 | element 8, asphere |
| 16 | 966.804 | 0.5 | 1.84666 / 23.9 | element 9 |
| 17 | 8.748 | 0.32 | air |  |
| 18 | 14.589 | 2.15 | 1.59522 / 67.7 | element 10 |
| 19 | -9.676 | d19 | air |  |
| 20 | -8.119 | 0.4 | 1.59522 / 67.7 | element 11 |
| 21 | -20.29 | d21 | air |  |
| 22 | 25.112 | 2.1 | 1.788 / 47.4 | element 12 |
| 23 | -15.972 | 0.5 | 1.92286 / 18.9 | element 13 |
| 24 | -27.452 | d24 | air |  |
| 25 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | -2.83813 | 2.11053E-04 | -6.5188E-07 | -2.08564E-07 | 5.60738E-09 | -2.15153E-11 |
| 15 | 2.9858 | -1.50771E-04 | -6.94081E-06 | 9.59172E-07 | -2.42917E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.62 | mm | 0.0185 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.77 | mm | 0.0271 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.85 deg, position 1 | 3.1 | mm | 0.062 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 14.88 | mm | 0.0595 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 46.2 | mm | 0.185 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.72 | mm | 0.0231 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
