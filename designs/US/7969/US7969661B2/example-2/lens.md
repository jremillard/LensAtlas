# Zoom lens, 10 elements, 14.24 to 41.25 mm, f/3.64 to 5.77

- lens: US7969661B2/example-2
- source: US7969661B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.24 to 41.25
- f_number: 3.64 to 5.77
- half_field_deg: 41.6 to 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Wide angle zoom lens and image pickup device
using the same". It has 10 elements and 3 aspheric surfaces. The focal length is 14.24 to 41.25 mm
at f/3.64 to 5.77, with a half field of 41.6 to 14.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d17 |
|---|---|---|---|---|---|
| 1 | 14.24 | 3.64 | 41.6 | 32.663 | 12.807 |
| 2 | 24.42 | 4.49 | 25 | 13.035 | 24.506 |
| 3 | 41.25 | 5.77 | 14.9 | 1.832 | 43.973 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.182 | 1.95 | 1.7725 / 49.6 | element 1 |
| 2 | 14.997 | 0.2 | 1.5194 / 51.94 | element 2 |
| 3 | 12.346 | 6.068 | air | asphere |
| 4 | 63.423 | 1.5 | 1.6968 / 55.53 | element 3 |
| 5 | 36.384 | 1.051 | air |  |
| 6 | 22.408 | 3.147 | 1.84666 / 23.78 | element 4 |
| 7 | 40.445 | d7 | air |  |
| 8 | 22.598 | 2.635 | 1.83481 / 42.71 | element 5 |
| 9 | infinity | 3.257 | air |  |
| 10 | infinity | 0.9 | air | stop |
| 11 | 18.271 | 4.3 | 1.497 / 81.54 | element 6 |
| 12 | -20.672 | 1.147 | 1.90366 / 31.32 | element 7 |
| 13 | 18.683 | 4.903 | air |  |
| 14 | 253.605 | 1.966 | 1.6968 / 55.53 | element 8 |
| 15 | -32.861 | 0.199 | air |  |
| 16 | 150.067 | 2.122 | 1.58144 / 40.75 | element 9 |
| 17 | -51.731 | d17 | air |  |
| 18 | -28.645 | 2.2 | 1.52542 / 55.78 | element 10, asphere |
| 19 | -26.458 | 11.3 | air | asphere |
| 20 | infinity | 4.082 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.4661 | -1.1971E-05 | -8.1617E-08 | 2.2803E-10 | -1.8905E-12 |
| 18 | -6.7655 | 6.2372E-05 | 2.9966E-07 | -1.9333E-09 | 0 |
| 19 | -4.9999 | 8.7669E-05 | 3.2082E-07 | -1.5923E-09 | -6.2892E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.24 | mm | 0.057 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 16.13 | mm | 0.0645 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.6 deg, position 1 | 11.45 | mm | 0.229 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 24.42 | mm | 0.0977 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 16.13 | mm | 0.0645 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 41.25 | mm | 0.165 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 16.13 | mm | 0.0645 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_1` (calculated 16.1992), `bf_2` (calculated 16.2036): printed BF 16.13 is
  the fixed sum of the image-side spaces; paraxial focus of the rounded table differs by under 0.1
  mm (lens file matches).
