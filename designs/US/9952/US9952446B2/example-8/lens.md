# Zoom lens, 11 elements, 17.26 to 86.34 mm, f/1.85 to 2.47

- lens: US9952446B2/example-8
- source: US9952446B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.26 to 86.34
- f_number: 1.85 to 2.47
- half_field_deg: 9.86 to 1.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 2 aspheric surfaces. The focal length is 17.26 to 86.34
mm at f/1.85 to 2.47, with a half field of 9.86 to 1.99 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d12 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 17.26 | 1.85 | 9.86 | 2.14 | 15.45 | 6.54 | 7 |
| 2 | 48.58 | 2.03 | 3.53 | 12.28 | 5.31 | 4.18 | 9.36 |
| 3 | 86.34 | 2.47 | 1.99 | 16.63 | 0.96 | 7.89 | 5.65 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.785 | 4.35 | 1.48749 / 70.2 | element 1 |
| 2 | -233.42 | 0.15 | air |  |
| 3 | 26.269 | 6.28 | 1.497 / 81.5 | element 2 |
| 4 | 166.295 | 6.34 | air |  |
| 5 | 27.129 | 5.83 | 1.48749 / 70.2 | element 3 |
| 6 | -128.561 | 1.2 | 1.90366 / 31.3 | element 4 |
| 7 | 24.54 | d7 | air |  |
| 8 | 32.816 | 0.7 | 2.001 / 29.1 | element 5 |
| 9 | 9.886 | 2.71 | air |  |
| 10 | -9.293 | 0.7 | 1.6968 / 55.5 | element 6 |
| 11 | 22.115 | 1.43 | 1.95906 / 17.5 | element 7 |
| 12 | -53.299 | d12 | air |  |
| 13 | 9.359 | 3.9 | 1.6935 / 53.2 | element 8, asphere |
| 14 | -36.781 | 1.18 | air | asphere |
| 15 | infinity | 2.2 | air | stop |
| 16 | -16.465 | 0.6 | 1.85478 / 24.8 | element 9 |
| 17 | 9.121 | 0.34 | air |  |
| 18 | 12.877 | 2.67 | 1.48749 / 70.2 | element 10 |
| 19 | -14.437 | d19 | air |  |
| 20 | 16.996 | 2.04 | 1.91082 / 35.3 | element 11 |
| 21 | -105.99 | d21 | air |  |
| 22 | infinity | 2.34 | 1.51633 / 64.1 |  |
| 23 | infinity | 4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.572217 | 5.33522E-05 | 2.24784E-07 | -1.30744E-08 |
| 14 | 0 | 1.34763E-04 | -1.93585E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.26 | mm | 0.069 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 12.55 | mm | 0.0502 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 9.86 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 48.58 | mm | 0.194 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.9 | mm | 0.0596 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.53 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 86.34 | mm | 0.345 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 11.19 | mm | 0.0448 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.99 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
