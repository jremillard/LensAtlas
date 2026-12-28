# Zoom lens, 9 elements, 5.13 to 49.07 mm, f/3.4 to 5.98

- lens: US7692872B2/example-1
- source: US7692872B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.13 to 49.07
- f_number: 3.4 to 5.98
- half_field_deg: 41.13 to 4.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.13 to 49.07 mm at f/3.4
to 5.98, with a half field of 41.13 to 4.55 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.4 | 41.135 | 0.44 | 15.34 | 3.33 | 4.45 |
| 2 | 8.78 | 4.24 | 24.18 | 4.59 | 10.82 | 7.48 | 4.03 |
| 3 | 15.8 | 4.38 | 13.71 | 9.75 | 7.53 | 12.39 | 3.43 |
| 4 | 27.99 | 5.37 | 7.915 | 13.95 | 4.36 | 17.59 | 3.59 |
| 5 | 49.07 | 5.98 | 4.555 | 18.8 | 1.43 | 20.23 | 3.33 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.7 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 18.29 | 0.29 | air |  |
| 3 | 20.285 | 2.68 | 1.83215 / 52.64 | element 2 |
| 4 | 224.814 | d4 | air |  |
| 5 | -274063.885 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 6 | 7.042 | 2.62 | air | asphere |
| 7 | -109.853 | 2.07 | 1.94595 / 17.98 | element 4 |
| 8 | -13.49 | 0.8 | 1.83481 / 42.71 | element 5 |
| 9 | 101.819 | d9 | air | asphere |
| 10 | infinity | 0.3 | air | stop |
| 11 | 5.36 | 2.31 | 1.497 / 81.54 | element 6, asphere |
| 12 | -13.893 | 0.1 | air | asphere |
| 13 | 6.596 | 1.51 | 1.7725 / 49.6 | element 7 |
| 14 | 8.76 | 0.8 | 2.00068 / 25.47 | element 8 |
| 15 | 3.811 | d15 | air |  |
| 16 | -863.224 | 2.67 | 1.7433 / 49.33 | element 9 |
| 17 | -12.066 | d17 | air | asphere |
| 18 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -4.84837E-05 | 1.75124E-06 | 8.67014E-10 | -5.50599E-11 |
| 6 | 0.872 | -1.23406E-04 | -1.07153E-06 | -2.49932E-07 | -2.37832E-09 |
| 9 | 0 | -3.30543E-04 | 5.07824E-07 | 6.33144E-08 | -1.16455E-08 |
| 11 | 0 | -6.97366E-04 | -1.98689E-07 | -5.74122E-07 | 2.10931E-07 |
| 12 | 0 | 5.88288E-04 | 7.94116E-06 | -3.06457E-07 | 2.97377E-07 |
| 17 | 0 | 9.09058E-05 | -1.34306E-06 | 2.8353E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.135 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.93 | mm | 0.0237 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 8.78 | mm | 0.0351 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.18 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.52 | mm | 0.0221 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 15.8 | mm | 0.0632 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.71 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.91 | mm | 0.0196 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 27.99 | mm | 0.112 | printed | TABLE-US-00001 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 7.915 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 5.08 | mm | 0.0203 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 49.07 | mm | 0.196 | printed | TABLE-US-00001 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.555 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.82 | mm | 0.0245 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- **Doubtful values** `bf_4` (calculated 5.05448), `bf_5` (calculated 4.77247): printed BF equals
  the table spaces with plates in air (total lens length adds up); the paraxial focus of the rounded
  data differs slightly.
