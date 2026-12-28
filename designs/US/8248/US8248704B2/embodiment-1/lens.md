# Zoom lens, 14 elements, 1 to 58.43 mm, f/2.02 to 5.27

- lens: US8248704B2/embodiment-1
- source: US8248704B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 58.43
- f_number: 2.02 to 5.27
- half_field_deg: 32.43 to 0.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 3 aspheric surfaces. The focal length is 1 to 58.43 mm
at f/2.02 to 5.27, with a half field of 32.43 to 0.62 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.02 | 32.43 | 0.48 | 14.56 | 0.39 | 4.23 |
| 2 | 12.06 | 2.72 | 3.02 | 11.32 | 3.73 | 3.82 | 0.8 |
| 3 | 58.43 | 5.27 | 0.62 | 14.02 | 1.02 | 0.61 | 4.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.815 | 0.58 | 1.84666 / 23.8 | element 1 |
| 2 | 12.127 | 2.03 | 1.497 / 81.5 | element 2 |
| 3 | -220.967 | 0.08 | air |  |
| 4 | 12.445 | 1.46 | 1.804 / 46.6 | element 3 |
| 5 | 37.656 | d5 | air |  |
| 6 | 12.67 | 0.28 | 1.883 / 40.8 | element 4 |
| 7 | 1.787 | 0.86 | air |  |
| 8 | -3.096 | 0.28 | 1.883 / 40.8 | element 5 |
| 9 | 10.475 | 0.08 | air |  |
| 10 | 5.947 | 0.75 | 1.92286 / 18.9 | element 6 |
| 11 | -12.992 | d11 | air |  |
| 12 | infinity | 0.24 | air | stop |
| 13 | 8.591 | 1.28 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -6.285 | 0.09 | air | asphere |
| 15 | 12.198 | 1.08 | 1.53927 / 64.7 | element 8 |
| 16 | -3.745 | 0.28 | 1.84666 / 23.8 | element 9 |
| 17 | -7.19 | d17 | air |  |
| 18 | -5.797 | 0.67 | 1.62987 / 30.5 | element 10 |
| 19 | -3.046 | 0.39 | 1.58313 / 59.4 | element 11 |
| 20 | 9.509 | d20 | air | asphere |
| 21 | 13.123 | 0.6 | 1.48749 / 70.2 | element 12 |
| 22 | -9.36 | 0.08 | air |  |
| 23 | 4.237 | 0.33 | 1.84666 / 23.8 | element 13 |
| 24 | 2.347 | 0.2 | air |  |
| 25 | 3.68 | 0.68 | 1.6968 / 55.5 | element 14 |
| 26 | -25.645 | 1.1 | air |  |
| 27 | infinity | 1.04 | 1.51633 / 64.2 |  |
| 28 | infinity | 1.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -1.59564 | -7.3901E-04 | 1.33976E-04 | -4.30989E-05 | 4.35545E-06 |
| 14 | -1.97071 | -5.89834E-04 | -5.77593E-06 | -5.8249E-06 | 0 |
| 20 | -18.6048 | -2.82783E-04 | -3.50267E-04 | 2.08345E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.81 | mm | 0.0112 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.43 deg, position 1 | 0.64 | mm | 0.0128 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 12.06 | mm | 0.0482 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.81 | mm | 0.0112 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.02 deg, position 2 | 0.64 | mm | 0.0128 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 58.43 | mm | 0.234 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.81 | mm | 0.0292 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.62 deg, position 3 | 0.64 | mm | 0.0128 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 0.604223): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 2.77463): BF printed 2.81 for all positions; at tele the
  2-decimal spaces of a 58x zoom give 2.775.
