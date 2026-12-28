# Zoom lens, 16 elements, 3.48 to 348 mm, f/3.3 to 7.3

- lens: US9946054B2/example-6
- source: US9946054B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.48 to 348
- f_number: 3.3 to 7.3
- half_field_deg: 40.61 to 0.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 16 elements and 2 aspheric surfaces. The focal length is 3.48 to 348 mm
at f/3.3 to 7.3, with a half field of 40.61 to 0.64 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d23 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.48 | 3.3 | 40.61 | 0.5 | 43.22 | 5.99 | 2.54 | 3.04 | 8.65 |
| 2 | 34.81 | 5.9 | 6.35 | 52.11 | 4.09 | 5.63 | 12.46 | 11.35 | 17.79 |
| 3 | 348 | 7.3 | 0.64 | 76.87 | 0.62 | 0.45 | 20.8 | 26.74 | 1.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.849 | 1.45 | 1.91082 / 35.3 | element 1 |
| 2 | 66.919 | 4.6 | 1.43875 / 94.9 | element 2 |
| 3 | 290.617 | 0.05 | air |  |
| 4 | 89.823 | 4.3 | 1.43875 / 94.9 | element 3 |
| 5 | -971.001 | 0.05 | air |  |
| 6 | 58.981 | 4.4 | 1.43875 / 94.9 | element 4 |
| 7 | 181.843 | d7 | air |  |
| 8 | 8028.99 | 0.69 | 1.83481 / 42.7 | element 5 |
| 9 | 8.729 | 4.2 | air |  |
| 10 | -38.448 | 0.55 | 1.804 / 46.6 | element 6 |
| 11 | 155.694 | 1.7 | air |  |
| 12 | -16.734 | 0.55 | 1.83481 / 42.7 | element 7 |
| 13 | -63.456 | 0.05 | air |  |
| 14 | 51.187 | 1.71 | 1.95906 / 17.5 | element 8 |
| 15 | -43.656 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 10.653 | 3.5 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -113.546 | 1.98 | air | asphere |
| 19 | 26.478 | 0.5 | 1.7725 / 49.6 | element 10 |
| 20 | 10.256 | 0.44 | air |  |
| 21 | 12.235 | 0.5 | 1.80518 / 25.4 | element 11 |
| 22 | 8.711 | 3.65 | 1.456 / 90.3 | element 12 |
| 23 | -21.088 | d23 | air |  |
| 24 | -109.906 | 0.35 | 1.7725 / 49.6 | element 13 |
| 25 | 8.692 | 1.25 | 1.6727 / 32.1 | element 14 |
| 26 | 40.178 | d26 | air |  |
| 27 | 21.785 | 2.8 | 1.7432 / 49.3 | element 15 |
| 28 | -19.604 | 0.46 | 1.95906 / 17.5 | element 16 |
| 29 | -41.971 | d29 | air |  |
| 30 | infinity | 1 | 1.51633 / 64.1 |  |
| 31 | infinity | 1.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 0 | -7.62681E-05 | -1.35038E-06 | -7.47938E-09 |
| 18 | 0 | 3.66618E-05 | -1.90867E-06 | 4.01731E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.48 | mm | 0.0139 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.71 | mm | 0.0428 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.61 deg, position 1 | 2.98 | mm | 0.0596 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 34.81 | mm | 0.139 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 19.85 | mm | 0.0794 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.35 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 348 | mm | 1.39 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.62 | mm | 0.174 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.64 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.45691): the printed height is that without distortion.
