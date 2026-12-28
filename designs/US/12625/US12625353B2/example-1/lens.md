# Zoom lens, 11 elements, 14.4 to 29.1 mm, f/4.1 to 6.4

- lens: US12625353B2/example-1
- source: US12625353B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.4 to 29.1
- f_number: 4.1 to 6.4
- half_field_deg: 43.34 to 25.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and apparatus including the same".
It has 11 elements and 4 aspheric surfaces. The focal length is 14.4 to 29.1 mm at f/4.1 to 6.4,
with a half field of 43.34 to 25.11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 14.4 | 4.1 | 43.34 | 16.23 | 1.45 | 3.98 |
| 2 | 20.23 | 5.04 | 33.98 | 8.82 | 2.48 | 10.37 |
| 3 | 29.1 | 6.4 | 25.11 | 1.41 | 6.02 | 14.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 235.833 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 10.085 | 4.16 | air |  |
| 3 | -895.559 | 2.5 | 1.5311 / 55.9 | element 2, asphere |
| 4 | 44.647 | 1.74 | air | asphere |
| 5 | 64.099 | 1.78 | 2.0509 / 26.9 | element 3 |
| 6 | -162.178 | d6 | air |  |
| 7 | -459.615 | 2.29 | 1.48749 / 70.2 | element 4 |
| 8 | -33.943 | 4 | air |  |
| 9 | 18.56 | 3.57 | 1.6968 / 55.5 | element 5 |
| 10 | -16.15 | 1 | 1.90043 / 37.4 | element 6 |
| 11 | -62.644 | 1.84 | air |  |
| 12 | infinity | 4.68 | air | stop |
| 13 | 25.922 | 1 | 1.83481 / 42.7 | element 7 |
| 14 | 8.456 | 4.21 | 1.497 / 81.5 | element 8 |
| 15 | -26.343 | d15 | air |  |
| 16 | -34.878 | 0.8 | 1.61772 / 49.8 | element 9 |
| 17 | 139.823 | 4.14 | air |  |
| 18 | -9.417 | 2 | 1.5311 / 55.9 | element 10, asphere |
| 19 | -12.991 | d19 | air | asphere |
| 20 | -120 | 4.63 | 1.63854 / 55.4 | element 11 |
| 21 | -24.348 | 11.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -8.12193E-05 | 8.99724E-07 | -1.19209E-08 |
| 4 | 0 | -1.2841E-04 | 3.6915E-07 | -1.09948E-08 |
| 18 | 0 | 2.77887E-04 | 6.15575E-06 | -2.56537E-08 |
| 19 | 0 | 2.14784E-04 | 3.85389E-06 | -2.47687E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4 | mm | 0.0576 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.34 deg, position 1 | 11.42 | mm | 0.228 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 20.23 | mm | 0.0809 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 11.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 33.98 deg, position 2 | 12.56 | mm | 0.251 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 11.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 25.11 deg, position 3 | 13.22 | mm | 0.264 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
