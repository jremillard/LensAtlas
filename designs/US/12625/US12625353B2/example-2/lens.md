# Zoom lens, 11 elements, 12.4 to 29.1 mm, f/4.1 to 6.4

- lens: US12625353B2/example-2
- source: US12625353B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.4 to 29.1
- f_number: 4.1 to 6.4
- half_field_deg: 47.91 to 25.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and apparatus including the same".
It has 11 elements and 2 aspheric surfaces. The focal length is 12.4 to 29.1 mm at f/4.1 to 6.4,
with a half field of 47.91 to 25.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 12.4 | 4.1 | 47.91 | 19.82 | 1.77 | 4.41 |
| 2 | 18.66 | 5.1 | 36.37 | 10.85 | 2.36 | 12.78 |
| 3 | 29.1 | 6.4 | 25.2 | 1.88 | 6.01 | 18.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.396 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 13.292 | 5.69 | air |  |
| 3 | -323.606 | 1 | 1.59282 / 68.6 | element 2 |
| 4 | 16.748 | 2.92 | air |  |
| 5 | 20.652 | 2.29 | 1.84666 / 23.8 | element 3 |
| 6 | 36.566 | d6 | air |  |
| 7 | -301.068 | 3.73 | 1.48749 / 70.2 | element 4 |
| 8 | -30.039 | 4.78 | air |  |
| 9 | infinity | 0.5 | air | stop |
| 10 | 19.485 | 3.34 | 1.83481 / 42.7 | element 5 |
| 11 | -14.251 | 1.9 | 1.90366 / 31.3 | element 6 |
| 12 | infinity | 4.14 | air |  |
| 13 | 25.728 | 1 | 1.83481 / 42.7 | element 7 |
| 14 | 9.171 | 3.79 | 1.497 / 81.5 | element 8 |
| 15 | -26.368 | d15 | air |  |
| 16 | -23.072 | 0.8 | 1.51742 / 52.4 | element 9 |
| 17 | 82.694 | 2.02 | air |  |
| 18 | -15.829 | 2 | 1.5311 / 55.9 | element 10, asphere |
| 19 | -21.57 | d19 | air | asphere |
| 20 | -120 | 4.42 | 1.7725 / 49.6 | element 11 |
| 21 | -27.671 | 12.13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 18 | 0 | 3.32711E-04 | 1.73403E-06 | -1.45204E-08 |
| 19 | 0 | 3.39522E-04 | 1.63472E-06 | -1.61755E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.13 | mm | 0.0485 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.91 deg, position 1 | 11.38 | mm | 0.228 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 18.66 | mm | 0.0746 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.13 | mm | 0.0485 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 36.37 deg, position 2 | 12.87 | mm | 0.257 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 12.13 | mm | 0.0485 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 25.2 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
