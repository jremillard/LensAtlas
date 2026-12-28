# Zoom lens, 12 elements, 3.65 to 28.98 mm, f/1.44 to 3.3

- lens: US12724253B2/example-4
- source: US12724253B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.65 to 28.98
- f_number: 1.44 to 3.3
- half_field_deg: 55.62 to 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus, and image
pickup system". It has 12 elements and 2 aspheric surfaces. The focal length is 3.65 to 28.98 mm at
f/1.44 to 3.3, with a half field of 55.62 to 6.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 3.65 | 1.44 | 55.62 | 48 | 1.09 | 0.96 |
| 2 | 14.34 | 2.58 | 12.8 | 9.9 | 2.36 | 13.87 |
| 3 | 28.98 | 3.3 | 6.3 | 1.34 | 10.54 | 19.86 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.188 | 1.29 | 1.497 / 81.5 | element 1 |
| 2 | 14.006 | 8 | air |  |
| 3 | -35.563 | 0.86 | 1.7725 / 49.6 | element 2 |
| 4 | 16.513 | 0.17 | air |  |
| 5 | 17.223 | 2.79 | 1.95906 / 17.5 | element 3 |
| 6 | 39.26 | d6 | air |  |
| 7 | infinity | 0.09 | air | stop |
| 8 | 12.544 | 3.78 | 1.59201 / 67 | element 4, asphere |
| 9 | -98.106 | 0.17 | air | asphere |
| 10 | 14.787 | 3.12 | 1.713 / 53.9 | element 5 |
| 11 | -345.49 | 0.6 | 1.72825 / 28.5 | element 6 |
| 12 | 9.231 | 4.68 | air |  |
| 13 | -17.632 | 0.72 | 1.6968 / 55.5 | element 7 |
| 14 | -16.355 | 0.17 | air |  |
| 15 | 15.66 | 0.6 | 1.89286 / 20.4 | element 8 |
| 16 | 13.461 | 3.97 | 1.59522 / 67.7 | element 9 |
| 17 | -36.323 | d17 | air |  |
| 18 | -39.722 | 1.17 | 1.95906 / 17.5 | element 10 |
| 19 | -16.902 | 1.13 | air |  |
| 20 | -12.305 | 0.6 | 1.7888 / 28.4 | element 11 |
| 21 | -533.81 | d21 | air |  |
| 22 | 11.894 | 0.92 | 1.883 / 40.8 | element 12 |
| 23 | 17.308 | 2.6 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 8 | -0.320404 | -2.55905E-05 |
| 9 | 2.83697 | 4.40781E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.65 | mm | 0.0146 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.13 | mm | 0.0165 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 55.62 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 14.34 | mm | 0.0574 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.13 | mm | 0.0165 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 28.98 | mm | 0.116 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.13 | mm | 0.0165 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 4.17289): printed BF is the sum of the printed distances
  behind the last lens; the paraxial focus of the printed rows differs slightly at this position.
