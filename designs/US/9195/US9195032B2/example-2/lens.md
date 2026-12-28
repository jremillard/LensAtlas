# Zoom lens, 8 elements, 4.51 to 17.29 mm, f/2.05 to 4.81

- lens: US9195032B2/example-2
- source: US9195032B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.51 to 17.29
- f_number: 2.05 to 4.81
- half_field_deg: 41.92 to 12.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus equipped with zoom lens
with bent optical path". It has 8 elements and 7 aspheric surfaces. The focal length is 4.51 to
17.29 mm at f/2.05 to 4.81, with a half field of 41.92 to 12.96 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.51 | 2.05 | 41.925 | 18.1 | 3.2 | 2.46 | 1.71 |
| 2 | 8.74 | 3.26 | 24.995 | 10.33 | 1.19 | 13.22 | 0.73 |
| 3 | 17.29 | 4.81 | 12.96 | 1.1 | 2.84 | 21.03 | 0.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -54.294 | 0.7 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 6.845 | 2.61 | air | asphere |
| 3 | infinity | 9.8 | 1.83481 / 42.71 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 22.599 | 1.43 | 1.92286 / 18.9 | element 2 |
| 6 | 45.973 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 8.871 | 2.98 | 1.58313 / 59.38 | element 3, asphere |
| 9 | -23.063 | 0.2 | air | asphere |
| 10 | 8.797 | 2.16 | 1.51633 / 64.14 | element 4 |
| 11 | 17.916 | 0.5 | 1.84666 / 23.78 | element 5 |
| 12 | 6.177 | 1.19 | air |  |
| 13 | -787.254 | 1.37 | 1.497 / 81.54 | element 6 |
| 14 | -11.469 | d14 | air |  |
| 15 | 24 | 0.7 | 1.51633 / 64.14 | element 7 |
| 16 | 7.134 | d16 | air | asphere |
| 17 | 28.124 | 2.82 | 1.58313 / 59.38 | element 8, asphere |
| 18 | -9.074 | d18 | air | asphere |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.4 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.02651E-04 | 2.83302E-06 | -4.57126E-08 | 2.94908E-10 |
| 2 | -0.394 | -3.64706E-04 | 5.3967E-07 | -4.12932E-08 | 0 |
| 8 | -0.279 | -8.84624E-05 | 3.94663E-07 | 0 | 0 |
| 9 | 0 | 2.79476E-04 | -1.38828E-06 | 1.48287E-08 | 0 |
| 16 | 0 | -1.22727E-04 | 8.94531E-06 | -5.91601E-07 | 0 |
| 17 | 0 | -3.46583E-04 | -2.54819E-06 | 4.74526E-07 | 0 |
| 18 | 0 | 1E-03 | -3.17235E-05 | 9.68103E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.51 | mm | 0.018 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.03 | mm | 0.0121 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.925 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 8.74 | mm | 0.035 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.03 | mm | 0.00812 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.995 deg, position 2 | 4.16 | mm | 0.0832 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 17.29 | mm | 0.0692 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.82 | mm | 0.00864 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.96 deg, position 3 | 4.16 | mm | 0.0832 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `bf_2` (calculated 2.05097), `bf_3` (calculated 1.84047): printed BF does not
  follow exactly from the 2-decimal table spaces (paraxial focus differs by 0.01-0.05).
