# Zoom lens, 16 elements, 3.69 to 276.75 mm, f/3.3 to 6.9

- lens: US9946054B2/example-8
- source: US9946054B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.69 to 276.75
- f_number: 3.3 to 6.9
- half_field_deg: 38.45 to 0.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 16 elements and 2 aspheric surfaces. The focal length is 3.69 to 276.75
mm at f/3.3 to 6.9, with a half field of 38.45 to 0.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d15 | d22 | d25 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.69 | 3.3 | 38.45 | 0.61 | 43.09 | 3.56 | 2.45 | 2.58 | 8.37 | 1.49 |
| 2 | 31.99 | 5.7 | 6.91 | 50.34 | 3.89 | 6.1 | 13.73 | 9.4 | 13.29 | 2.54 |
| 3 | 276.75 | 6.9 | 0.8 | 78.51 | 0.62 | 0.46 | 20.59 | 22.29 | 2.61 | 1.82 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.24 | 1.5 | 1.91082 / 35.3 | element 1 |
| 2 | 63.423 | 0.95 | air |  |
| 3 | 77.51 | 4.2 | 1.497 / 81.5 | element 2 |
| 4 | -372.197 | 0.05 | air |  |
| 5 | 47.699 | 4.95 | 1.43875 / 94.9 | element 3 |
| 6 | 490.395 | d6 | air |  |
| 7 | -481.139 | 0.69 | 1.83481 / 42.7 | element 4 |
| 8 | 9.025 | 3.7 | air |  |
| 9 | -67.315 | 0.55 | 1.804 / 46.6 | element 5 |
| 10 | 89.965 | 1.67 | air |  |
| 11 | -18.31 | 0.55 | 1.83481 / 42.7 | element 6 |
| 12 | -77.206 | 0.05 | air |  |
| 13 | 36.67 | 1.71 | 1.95906 / 17.5 | element 7 |
| 14 | -73.395 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 10.354 | 2.76 | 1.55332 / 71.7 | element 8, asphere |
| 17 | -540.608 | 2.27 | air | asphere |
| 18 | 29.469 | 0.5 | 1.7725 / 49.6 | element 9 |
| 19 | 9.977 | 0.45 | air |  |
| 20 | 12.5 | 0.5 | 1.80518 / 25.4 | element 10 |
| 21 | 9.075 | 3.68 | 1.497 / 81.5 | element 11 |
| 22 | -20.052 | d22 | air |  |
| 23 | -57.514 | 0.35 | 1.7725 / 49.6 | element 12 |
| 24 | 10.615 | 1.25 | 1.6727 / 32.1 | element 13 |
| 25 | 59.741 | d25 | air |  |
| 26 | 23.478 | 2.8 | 1.7432 / 49.3 | element 14 |
| 27 | -17.217 | 0.46 | 1.95906 / 17.5 | element 15 |
| 28 | -32.674 | d28 | air |  |
| 29 | -33 | 0.5 | 1.51633 / 64.1 | element 16 |
| 30 | -94.5 | d30 | air |  |
| 31 | infinity | 1 | 1.51633 / 64.1 |  |
| 32 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | -3.79769E-05 | -2.23452E-06 | -1.20963E-08 |
| 17 | 0 | 8.38291E-05 | -3.00299E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.69 | mm | 0.0148 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.55 | mm | 0.0102 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.45 deg, position 1 | 2.93 | mm | 0.0586 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 31.99 | mm | 0.128 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.6 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.91 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 276.75 | mm | 1.11 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.87 | mm | 0.138 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.8 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.43476): the printed height is that without distortion.
