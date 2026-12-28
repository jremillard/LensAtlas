# Zoom lens, 16 elements, 3.5 to 349.15 mm, f/3.3 to 7.33

- lens: US9946054B2/example-5
- source: US9946054B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.5 to 349.15
- f_number: 3.3 to 7.33
- half_field_deg: 40.45 to 0.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 16 elements and 2 aspheric surfaces. The focal length is 3.5 to 349.15
mm at f/3.3 to 7.33, with a half field of 40.45 to 0.64 degrees. The table gives 3 positions.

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
| 1 | 3.5 | 3.3 | 40.45 | 0.65 | 43.84 | 4.48 | 2.1 | 3.72 | 8.65 |
| 2 | 34.95 | 5.9 | 6.33 | 54.3 | 4.31 | 5.58 | 11.38 | 13.75 | 15.31 |
| 3 | 349.15 | 7.33 | 0.64 | 79.57 | 0.6 | 0.49 | 18.07 | 28.35 | 1.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.99 | 1.45 | 1.91082 / 35.3 | element 1 |
| 2 | 68.442 | 4.6 | 1.43875 / 94.9 | element 2 |
| 3 | 278.649 | 0.05 | air |  |
| 4 | 95.063 | 4.4 | 1.43875 / 94.9 | element 3 |
| 5 | -711.794 | 0.05 | air |  |
| 6 | 60.097 | 4.4 | 1.43875 / 94.9 | element 4 |
| 7 | 186.342 | d7 | air |  |
| 8 | -334.745 | 0.69 | 1.83481 / 42.7 | element 5 |
| 9 | 9.091 | 4.2 | air |  |
| 10 | -33.978 | 0.55 | 1.804 / 46.6 | element 6 |
| 11 | 99.713 | 1.7 | air |  |
| 12 | -17.217 | 0.55 | 1.83481 / 42.7 | element 7 |
| 13 | -54.641 | 0.05 | air |  |
| 14 | 54.907 | 1.71 | 1.95906 / 17.5 | element 8 |
| 15 | -43.318 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 10.638 | 3.5 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -88.378 | 1.86 | air | asphere |
| 19 | 26.571 | 0.5 | 1.7725 / 49.6 | element 10 |
| 20 | 10.345 | 0.44 | air |  |
| 21 | 12.157 | 0.5 | 1.80518 / 25.4 | element 11 |
| 22 | 8.906 | 3.65 | 1.456 / 90.3 | element 12 |
| 23 | -17.988 | d23 | air |  |
| 24 | -608.977 | 0.35 | 1.7725 / 49.6 | element 13 |
| 25 | 7.642 | 1.25 | 1.6727 / 32.1 | element 14 |
| 26 | 20.43 | d26 | air |  |
| 27 | 22.032 | 2.8 | 1.7432 / 49.3 | element 15 |
| 28 | -17.55 | 0.46 | 1.95906 / 17.5 | element 16 |
| 29 | -34.185 | d29 | air |  |
| 30 | infinity | 1 | 1.51633 / 64.1 |  |
| 31 | infinity | 1.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 0 | -6.91642E-05 | -5.84855E-07 | -4.40916E-09 |
| 18 | 0 | 7.44965E-05 | -8.56635E-07 | 6.78988E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.71 | mm | 0.0428 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.45 deg, position 1 | 2.98 | mm | 0.0596 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 34.95 | mm | 0.14 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 17.37 | mm | 0.0695 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.33 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 349.15 | mm | 1.4 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.44 | mm | 0.175 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.64 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.45023): the printed height is that without distortion.
