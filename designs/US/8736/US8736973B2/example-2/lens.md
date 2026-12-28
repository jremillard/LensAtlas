# Zoom lens, 7 elements, 4.9 to 19 mm, f/2.06 to 5.7

- lens: US8736973B2/example-2
- source: US8736973B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.9 to 19
- f_number: 2.06 to 5.7
- half_field_deg: 34.76 to 11.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 7 elements and 4 aspheric surfaces. The focal length is 4.9 to 19 mm at
f/2.06 to 5.7, with a half field of 34.76 to 11.53 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 4.9 | 2.06 | 34.76 | 14.63 | 3.04 | 2.27 |
| 2 | 9.63 | 4.6 | 21.92 | 6.02 | 9.48 | 2.18 |
| 3 | 19 | 5.7 | 11.53 | 1.62 | 21.98 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12734.763 | 1.1 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 5.371 | 2.47 | air | asphere |
| 3 | 10.589 | 1.6 | 1.92286 / 18.9 | element 2 |
| 4 | 23.646 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 6.488 | 2.3 | 1.7433 / 49.3 | element 3, asphere |
| 7 | 272.676 | 0.3 | air | asphere |
| 8 | 7.143 | 1.75 | 1.8061 / 40.9 | element 4 |
| 9 | -29.354 | 0.5 | 2.00069 / 25.5 | element 5 |
| 10 | 4.173 | 1.45 | air |  |
| 11 | 12.296 | 1.2 | 1.83481 / 42.7 | element 6 |
| 12 | 95.801 | 1.3 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | 14.891 | 1.7 | 1.58313 / 59.4 | element 7 |
| 15 | -35.565 | d15 | air |  |
| 16 | infinity | 0.95 | 1.51633 / 64.1 |  |
| 17 | infinity | 1.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -754512000 | -4.96945E-05 | 9.80089E-07 | -2.93189E-09 | 0 |
| 2 | -1.8475 | 8.96608E-04 | -1.32261E-05 | 3.8856E-07 | -4.26518E-09 |
| 6 | 0.0666357 | -1.78667E-04 | 2.32749E-06 | 2.74312E-07 | 1.90745E-08 |
| 7 | -713.425 | 1.81194E-04 | 1.34182E-05 | 7.1095E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.9 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.05 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.76 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 9.63 | mm | 0.0385 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.05 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.92 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 19 | mm | 0.076 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.05 | mm | 0.0095 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.53 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 3.03584), `ih_2` (calculated 3.74465): the printed height
  is that without distortion.
- **Doubtful values** `bf_2` (calculated 1.03811), `bf_3` (calculated 1.01062): BF is the table's
  last distance (same at all positions); the paraxial focus from the rounded data and variable
  spaces differs slightly.
