# Zoom lens, 15 elements, 4.3 to 387.01 mm, f/1.89 to 7.78

- lens: US11703669B2/example-3
- source: US11703669B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.3 to 387.01
- f_number: 1.89 to 7.78
- half_field_deg: 37.2 to 0.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
15 elements and 6 aspheric surfaces. The focal length is 4.3 to 387.01 mm at f/1.89 to 7.78, with a
half field of 37.2 to 0.48 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d17 | d18 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.3 | 1.89 | 37.2 | 1 | 75.95 | 9.87 | 5.18 | 3.04 |
| 2 | 16.71 | 2.58 | 10.7 | 37.97 | 38.97 | 4.34 | 7.37 | 6.38 |
| 3 | 387.01 | 7.78 | 0.48 | 74.95 | 2 | 1 | 1 | 16.09 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.942 | 1.5 | 2.0033 / 28.3 | element 1 |
| 2 | 66.975 | 8.51 | 1.437 / 95.1 | element 2 |
| 3 | 1167.318 | 0.1 | air |  |
| 4 | 79.643 | 2.11 | 1.92286 / 18.9 | element 3 |
| 5 | 100.254 | 0.17 | air |  |
| 6 | 83.623 | 6.32 | 1.437 / 95.1 | element 4 |
| 7 | -2236.673 | 0.1 | air |  |
| 8 | 61.953 | 4.3 | 1.437 / 95.1 | element 5 |
| 9 | 194.321 | d9 | air |  |
| 10 | -37.584 | 1 | 1.85135 / 40.1 | element 6, asphere |
| 11 | 102.507 | 0.48 | air | asphere |
| 12 | 28.047 | 1 | 1.8515 / 40.8 | element 7 |
| 13 | 14.827 | 4.18 | air |  |
| 14 | -50.916 | 1 | 1.8515 / 40.8 | element 8 |
| 15 | 14.999 | 0.7 | air |  |
| 16 | 17.787 | 3.23 | 1.95906 / 17.5 | element 9 |
| 17 | 121.436 | d17 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 17.929 | 5.75 | 1.58313 / 59.4 | element 10, asphere |
| 20 | -23.164 | 1 | air | asphere |
| 21 | -72.907 | 3.03 | 1.497 / 81.5 | element 11 |
| 22 | -17.116 | 1.79 | air |  |
| 23 | 67.41 | 1 | 1.9165 / 31.6 | element 12 |
| 24 | 9.058 | 4.15 | air |  |
| 25 | 17.769 | 3.85 | 1.497 / 81.5 | element 13 |
| 26 | -11.081 | d26 | air |  |
| 27 | -61.52 | 0.73 | 1.883 / 40.8 | element 14 |
| 28 | 9.529 | d28 | air |  |
| 29 | 156.124 | 2.93 | 1.68893 / 31.2 | element 15, asphere |
| 30 | -11.167 | 2 | air | asphere |
| 31 | infinity | 1.05 | 1.51633 / 64.1 |  |
| 32 | infinity | 3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 1.54002E-04 | -3.90451E-07 | 5.058E-10 |
| 11 | 0 | 1.24854E-04 | 1.71524E-07 | 1.23159E-10 |
| 19 | 0 | -5.94637E-05 | 5.41774E-07 | -1.54659E-09 |
| 20 | 0 | 1.4187E-04 | 3.96335E-07 | 5.82912E-10 |
| 29 | 0 | -3.19162E-04 | -1.58383E-05 | 1.8114E-07 |
| 30 | 0 | -2.06194E-04 | -9.8591E-06 | 1.31021E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.69 | mm | 0.0228 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.2 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 16.71 | mm | 0.0668 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.69 | mm | 0.0228 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.7 deg, position 2 | 3.2 | mm | 0.064 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 387.01 | mm | 1.55 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.69 | mm | 0.194 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.48 deg, position 3 | 3.2 | mm | 0.064 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_1` (calculated 5.66597): printed BF 5.69 is the fixed spacing sum; paraxial
  image at this position is 5.666.
- **Doubtful value** `bf_2` (calculated 5.66658): same, paraxial image is 5.667.
