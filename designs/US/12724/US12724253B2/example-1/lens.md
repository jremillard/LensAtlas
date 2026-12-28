# Zoom lens, 11 elements, 3.62 to 17.81 mm, f/1.44 to 2.58

- lens: US12724253B2/example-1
- source: US12724253B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.62 to 17.81
- f_number: 1.44 to 2.58
- half_field_deg: 56.26 to 10.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus, and image
pickup system". It has 11 elements and one aspheric surface. The focal length is 3.62 to 17.81 mm at
f/1.44 to 2.58, with a half field of 56.26 to 10.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 3.62 | 1.44 | 56.26 | 30.63 | 0.96 | 0.98 |
| 2 | 9.96 | 2.19 | 18.6 | 8.04 | 2.18 | 9.71 |
| 3 | 17.81 | 2.58 | 10.3 | 1.31 | 8.9 | 12.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.527 | 0.93 | 1.59522 / 67.7 | element 1 |
| 2 | 11.379 | 5.79 | air |  |
| 3 | -27.255 | 0.67 | 1.72916 / 54.7 | element 2 |
| 4 | 13.849 | 0.2 | air |  |
| 5 | 14.878 | 2.22 | 1.95906 / 17.5 | element 3 |
| 6 | 34.667 | d6 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 13.773 | 5.1 | 1.55332 / 71.7 | element 4, conic |
| 9 | -36.742 | 0.17 | air | asphere |
| 10 | 16.256 | 3.33 | 1.95375 / 32.3 | element 5 |
| 11 | -26.737 | 0.6 | 1.85478 / 24.8 | element 6 |
| 12 | 9.491 | 4.2 | air |  |
| 13 | 15.713 | 0.6 | 1.85478 / 24.8 | element 7 |
| 14 | 12.031 | 4.66 | 1.59522 / 67.7 | element 8 |
| 15 | -17.062 | d15 | air |  |
| 16 | -17.547 | 0.82 | 1.95906 / 17.5 | element 9 |
| 17 | -13.209 | 1.16 | air |  |
| 18 | -10.722 | 0.6 | 1.6727 / 32.1 | element 10 |
| 19 | -29.412 | d19 | air |  |
| 20 | 9.948 | 0.88 | 1.8919 / 37.1 | element 11 |
| 21 | 12.792 | 2.61 | air |  |
| 22 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 8 | -1.57466 | 0 |
| 9 | 0 | 5.62163E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.62 | mm | 0.0145 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.14 | mm | 0.0166 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 56.26 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 9.96 | mm | 0.0398 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.14 | mm | 0.0166 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 17.81 | mm | 0.0712 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.14 | mm | 0.0166 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 4.11481): printed BF is the sum of the printed distances
  behind the last lens; the paraxial focus of the printed rows differs slightly at this position.
