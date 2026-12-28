# Zoom lens, 14 elements, 3.2 to 31.25 mm, f/1.44 to 3

- lens: US8878982B2/example-2
- source: US8878982B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.2 to 31.25
- f_number: 1.44 to 3
- half_field_deg: 26.59 to 2.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the same". It has 14 elements and 2 aspheric surfaces. The focal length is 3.2 to 31.25 mm at
f/1.44 to 3, with a half field of 26.59 to 2.85 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.2 | 1.44 | 26.59 | 0.72 | 7.76 | 7.29 | 3.97 | 0.59 |
| 2 | 12.02 | 2.7 | 7.41 | 9.3 | 1.12 | 5.36 | 2.23 | 2.33 |
| 3 | 31.25 | 3 | 2.85 | 12.31 | 1.97 | 1.5 | 3.96 | 0.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.532 | 0.85 | 1.84666 / 23.9 | element 1 |
| 2 | 15.2 | 3.55 | 1.60311 / 60.6 | element 2 |
| 3 | -7448.444 | 0.2 | air |  |
| 4 | 13.889 | 2.17 | 1.6968 / 55.5 | element 3 |
| 5 | 38.986 | d5 | air |  |
| 6 | 35.583 | 0.65 | 1.883 / 40.8 | element 4 |
| 7 | 6.294 | 0.77 | air |  |
| 8 | 16.05 | 0.65 | 1.83481 / 42.7 | element 5 |
| 9 | 4.25 | 1.83 | air |  |
| 10 | -9.571 | 0.6 | 1.70154 / 41.2 | element 6 |
| 11 | 30.036 | 0.17 | air |  |
| 12 | 11.544 | 1.47 | 1.92286 / 18.9 | element 7 |
| 13 | -41.8 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 9.394 | 2.48 | 1.72903 / 54 | element 8, asphere |
| 16 | -17.893 | 0.17 | air | asphere |
| 17 | 25.77 | 0.6 | 1.84666 / 23.9 | element 9 |
| 18 | 8.13 | 0.52 | air |  |
| 19 | 14.805 | 3.15 | 1.48749 / 70.2 | element 10 |
| 20 | -7.265 | 0.8 | air |  |
| 21 | -33.289 | 1.6 | 1.80518 / 25.4 | element 11 |
| 22 | -6.812 | 0.6 | 1.70154 / 41.2 | element 12 |
| 23 | 7.222 | d23 | air |  |
| 24 | 8.04 | 3.12 | 1.713 / 53.9 | element 13 |
| 25 | -6.371 | 0.6 | 1.94595 / 18 | element 14 |
| 26 | -13.152 | d26 | air |  |
| 27 | infinity | 1 | 1.51633 / 64.1 |  |
| 28 | infinity | 3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A5 | A7 |
|---|---|---|---|
| 15 | -1.353 | 7.355E-05 | -1.892E-06 |
| 16 | -28.77 | 1.446E-04 | -2.575E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.25 | mm | 0.017 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 26.59 deg, position 1 | 1.54 | mm | 0.0308 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 12.02 | mm | 0.0481 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.99 | mm | 0.024 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.41 deg, position 2 | 1.54 | mm | 0.0308 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 31.25 | mm | 0.125 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.25 | mm | 0.017 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.85 deg, position 3 | 1.54 | mm | 0.0308 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_3` (calculated 4.23274): printed BF 4.25 is the sum of the rounded
  spacings; the paraxial focus of the printed data is 4.233.
