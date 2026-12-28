# Zoom lens, 15 elements, 3.91 to 239.59 mm, f/3.5 to 6.69

- lens: US9946054B2/example-1
- source: US9946054B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.91 to 239.59
- f_number: 3.5 to 6.69
- half_field_deg: 39.07 to 0.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements and 2 aspheric surfaces. The focal length is 3.91 to 239.59
mm at f/3.5 to 6.69, with a half field of 39.07 to 0.93 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d21 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.91 | 3.5 | 39.07 | 0.75 | 33.13 | 12.42 | 2.1 | 3.22 | 9 |
| 2 | 30.61 | 5.7 | 7.21 | 42.64 | 7.03 | 5.29 | 8.67 | 13.51 | 16.12 |
| 3 | 239.59 | 6.69 | 0.93 | 67.27 | 0.63 | 0.46 | 14.85 | 20.95 | 7.47 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.694 | 1.5 | 1.91082 / 35.3 | element 1 |
| 2 | 51.88 | 5.37 | 1.497 / 81.5 | element 2 |
| 3 | -352.628 | 0.05 | air |  |
| 4 | 47.383 | 4.03 | 1.497 / 81.5 | element 3 |
| 5 | 227.889 | d5 | air |  |
| 6 | 254.189 | 0.7 | 1.83481 / 42.7 | element 4 |
| 7 | 8.179 | 3.9 | air |  |
| 8 | -69.344 | 0.55 | 1.804 / 46.6 | element 5 |
| 9 | 69.344 | 1.35 | air |  |
| 10 | -26.448 | 0.55 | 1.83481 / 42.7 | element 6 |
| 11 | 124.436 | 0.05 | air |  |
| 12 | 24.466 | 1.71 | 1.95906 / 17.5 | element 7 |
| 13 | -190.981 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 9.65 | 2.85 | 1.55332 / 71.7 | element 8, asphere |
| 16 | -59.993 | 1.69 | air | asphere |
| 17 | 28.17 | 0.5 | 1.7725 / 49.6 | element 9 |
| 18 | 9.203 | 0.52 | air |  |
| 19 | 12.064 | 0.5 | 1.80518 / 25.4 | element 10 |
| 20 | 8.364 | 3.79 | 1.497 / 81.5 | element 11 |
| 21 | -22.277 | d21 | air |  |
| 22 | -139.087 | 0.35 | 1.7725 / 49.6 | element 12 |
| 23 | 8.37 | 1.36 | 1.68893 / 31.1 | element 13 |
| 24 | 26.638 | d24 | air |  |
| 25 | 20.41 | 2.76 | 1.65844 / 50.9 | element 14 |
| 26 | -19.71 | 0.46 | 1.95906 / 17.5 | element 15 |
| 27 | -36.854 | d27 | air |  |
| 28 | infinity | 1 | 1.51633 / 64.1 |  |
| 29 | infinity | 1.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | -1.05773E-04 | -2.88334E-06 | -3.31303E-08 |
| 16 | 0 | 3.98179E-05 | -3.82062E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.91 | mm | 0.0156 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.06 | mm | 0.0442 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.07 deg, position 1 | 3.18 | mm | 0.0636 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 30.61 | mm | 0.122 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 18.18 | mm | 0.0727 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.21 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 239.59 | mm | 0.958 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.53 | mm | 0.12 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.93 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.70377): the printed height is that without distortion.
