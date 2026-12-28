# Zoom lens, 11 elements, 4.6 to 20.7 mm, f/2.15 to 4.75

- lens: US12265206B2/example-4
- source: US12265206B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.6 to 20.7
- f_number: 2.15 to 4.75
- half_field_deg: 49.7 to 8.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
11 elements and 3 aspheric surfaces. The focal length is 4.6 to 20.7 mm at f/2.15 to 4.75, with a
half field of 49.7 to 8.87 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d21 |
|---|---|---|---|---|---|
| 1 | 4.6 | 2.15 | 49.7 | 13.96 | 2.76 |
| 2 | 12.65 | 3.44 | 14.6 | 2.82 | 9.59 |
| 3 | 20.7 | 4.75 | 8.87 | 0.35 | 16.41 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.715 | 0.7 | 2.0509 / 26.9 | element 1 |
| 2 | 13.857 | 0.3 | air |  |
| 3 | 16.039 | 0.5 | 1.90043 / 37.4 | element 2 |
| 4 | 10.215 | 1.45 | 1.8061 / 40.7 | element 3 |
| 5 | 18.501 | 2.6 | air | asphere |
| 6 | -9.702 | 0.45 | 1.497 / 81.5 | element 4 |
| 7 | 13.449 | 1.42 | 1.95906 / 17.5 | element 5 |
| 8 | 54.21 | d8 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 9.414 | 1.7 | 1.55332 / 71.7 | element 6, asphere |
| 11 | 41.607 | 0.15 | air | asphere |
| 12 | 8.424 | 3.56 | 1.497 / 81.5 | element 7 |
| 13 | -8.698 | 0.32 | air |  |
| 14 | -26.122 | 0.45 | 1.95906 / 17.5 | element 8 |
| 15 | 59.765 | 2.15 | air |  |
| 16 | 16.616 | 2.57 | 1.8 / 29.8 | element 9 |
| 17 | -37.428 | 0.91 | air |  |
| 18 | -5.269 | 0.45 | 1.90366 / 31.3 | element 10 |
| 19 | -12.264 | 0.4 | air |  |
| 20 | 24.204 | 0.95 | 1.95906 / 17.5 | element 11 |
| 21 | 32.823 | d21 | air |  |
| 22 | infinity | 0.5 | 1.52 / 61.4 |  |
| 23 | infinity | 0.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 1.11134E-04 | 1.26081E-06 | -1.14637E-08 | 1.38765E-09 |
| 10 | 0 | -4.4134E-04 | -1.37936E-05 | -1.78258E-06 | -1.74217E-10 |
| 11 | 0 | 7.93148E-05 | 2.65801E-06 | -2.77408E-06 | 7.50166E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.45 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.7 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 12.65 | mm | 0.0506 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.45 | mm | 0.00632 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 20.7 | mm | 0.0828 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.45 | mm | 0.0103 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_1` (calculated 0.442562), `bf_2` (calculated 0.430914), `bf_3` (calculated
  0.408308): printed BF 0.45 is the last space; the rounded data give a paraxial focus of 0.41-0.44.
