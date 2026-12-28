# Zoom lens, 8 elements, 5.1 to 47.14 mm, f/6.65 to 11

- lens: US7643224B2/example-2
- source: US7643224B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.1 to 47.14
- f_number: 6.65 to 11
- half_field_deg: 39.47 to 4.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 8 elements and 8 aspheric surfaces. The focal length is 5.1 to 47.14 mm at f/6.65
to 11, with a half field of 39.47 to 4.88 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 6.65 | 39.465 | 0.3 | 9.05 | 0.7 | 7.44 |
| 2 | 16.99 | 10.27 | 12.71 | 4.68 | 3.13 | 6.46 | 10.92 |
| 3 | 23 | 10.54 | 9.46 | 6.82 | 2.34 | 7.61 | 10.68 |
| 4 | 47.14 | 11 | 4.885 | 10.75 | 0.4 | 12.59 | 3.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.588 | 0.4 | 1.94595 / 17.98 | element 1 |
| 2 | 11.065 | 3.5 | 1.7725 / 49.6 | element 2 |
| 3 | 217.453 | d3 | air | asphere |
| 4 | -64.965 | 0.4 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 6.264 | 1.52 | air | asphere |
| 6 | 16.179 | 1.4 | 2.11764 / 16.79 | element 4 |
| 7 | -32.931 | 0.4 | 1.83481 / 42.71 | element 5 |
| 8 | 6.538 | d8 | air | asphere |
| 9 | infinity | 0.3 | air | stop |
| 10 | 2.82 | 1.2 | 1.497 / 81.54 | element 6, asphere |
| 11 | -28.531 | 0.1 | air | asphere |
| 12 | 3.539 | 0.4 | 2.0017 / 20.64 | element 7 |
| 13 | 2.472 | d13 | air | asphere |
| 14 | -9.573 | 1.4 | 1.7725 / 49.6 | element 8 |
| 15 | -6.332 | d15 | air | asphere |
| 16 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.06323E-05 | 6.50107E-08 | 0 | 0 |
| 4 | 0 | 1.10959E-03 | -3.98151E-05 | 7.08345E-07 | -4.95015E-09 |
| 5 | 0 | 2.1033E-03 | 8.27618E-05 | -1.28187E-07 | -4.93739E-09 |
| 8 | 0 | -1.87704E-03 | -1.17134E-05 | 1.1753E-06 | -5.48632E-09 |
| 10 | 0 | -8E-04 | -1.41957E-04 | -4.29901E-06 | -6.98073E-08 |
| 11 | 0 | 4.4918E-03 | 6.86008E-07 | 3.45136E-06 | -2.94729E-08 |
| 13 | 0 | 7.51152E-04 | 3.774E-04 | 0 | 0 |
| 15 | 0 | 3E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.89 | mm | 0.0356 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.465 deg, position 1 | 3.8 | mm | 0.076 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 16.99 | mm | 0.068 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.38 | mm | 0.0495 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.71 deg, position 2 | 3.8 | mm | 0.076 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 23 | mm | 0.092 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.14 | mm | 0.0486 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.46 deg, position 3 | 3.8 | mm | 0.076 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 47.14 | mm | 0.189 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.99 | mm | 0.0236 | printed | TABLE-US-00002 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 4.885 deg, position 4 | 3.8 | mm | 0.076 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_4` (calculated 5.03535): printed BF is the sum of the printed spacings
  (plates t/n); paraxial focus differs slightly.
