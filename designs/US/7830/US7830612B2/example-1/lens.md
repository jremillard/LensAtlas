# Zoom lens, 11 elements, 4.34 to 42.42 mm, f/3.1 to 5.77

- lens: US7830612B2/example-1
- source: US7830612B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.34 to 42.42
- f_number: 3.1 to 5.77
- half_field_deg: 41.6 to 5.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kanushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 4 aspheric surfaces. The focal length is 4.34 to 42.42
mm at f/3.1 to 5.77, with a half field of 41.6 to 5.19 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.34 | 3.1 | 41.6 | 0.46 | 13.63 | 1.53 | 2.29 | 4.08 |
| 2 | 13.47 | 4.38 | 15.95 | 12.62 | 5.23 | 2.77 | 7.64 | 2.82 |
| 3 | 42.42 | 5.77 | 5.19 | 24.1 | 0.85 | 3.01 | 12.97 | 2.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.387 | 0.91 | 1.84666 / 23.9 | element 1 |
| 2 | 29.238 | 3.92 | 1.48749 / 70.2 | element 2 |
| 3 | -274.226 | 0.63 | air |  |
| 4 | 33.397 | 2.47 | 1.713 / 53.9 | element 3 |
| 5 | 107.612 | d5 | air |  |
| 6 | 102.207 | 1.07 | 1.883 / 40.8 | element 4 |
| 7 | 5.722 | 2.8 | air |  |
| 8 | -22.53 | 0.89 | 1.7725 / 49.6 | element 5 |
| 9 | 17.499 | 0.08 | air |  |
| 10 | 10.741 | 2.69 | 1.92286 / 18.9 | element 6 |
| 11 | 72.161 | d11 | air |  |
| 12 | 15.035 | 0.99 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -13.224 | 1.28 | air | asphere |
| 14 | infinity | 2.03 | air | stop |
| 15 | 71.351 | 1.49 | 1.92286 / 18.9 | element 8 |
| 16 | 9.857 | 0.17 | air |  |
| 17 | 10.414 | 1.63 | 1.7725 / 49.6 | element 9 |
| 18 | -9.896 | d18 | air |  |
| 19 | 32.734 | 1.04 | 1.6935 / 53.2 | element 10, asphere |
| 20 | 5.68 | d20 | air | asphere |
| 21 | -610.102 | 1.6 | 1.883 / 40.8 | element 11 |
| 22 | -11.363 | d22 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -1.53973 | -1.70567E-04 | 2.06757E-05 | -1.75786E-06 | 8.45932E-09 |
| 13 | -3.81666 | 1.77528E-04 | 2.11832E-05 | -1.19231E-06 | 1.78553E-08 |
| 19 | 0.895045 | -7.28776E-05 | 8.74312E-06 | -2.04432E-07 | 3.51374E-09 |
| 20 | 0.370279 | 2.87976E-04 | -2.79339E-05 | 5.99582E-06 | -3.97598E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.34 | mm | 0.0174 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.6 deg, position 1 | 3.85 | mm | 0.077 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 13.47 | mm | 0.0539 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.94 | mm | 0.0158 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.95 deg, position 2 | 3.85 | mm | 0.077 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 42.42 | mm | 0.17 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.15 | mm | 0.0212 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.19 deg, position 3 | 3.85 | mm | 0.077 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 3.73114), `ih_2` (calculated 4.14833): the printed height
  is that without distortion.
