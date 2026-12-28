# Zoom lens, 13 elements, 17.86 to 85.85 mm, f/1.85 to 2.47

- lens: US9952446B2/example-1
- source: US9952446B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.86 to 85.85
- f_number: 1.85 to 2.47
- half_field_deg: 9.54 to 2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 2 aspheric surfaces. The focal length is 17.86 to 85.85
mm at f/1.85 to 2.47, with a half field of 9.54 to 2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 17.86 | 1.85 | 9.54 | 2.54 | 18.63 | 2.28 | 4.01 |
| 2 | 45.54 | 2.03 | 3.77 | 13.84 | 7.33 | 3.25 | 3.04 |
| 3 | 85.85 | 2.47 | 2 | 19.67 | 1.51 | 1.47 | 4.82 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.161 | 4.7 | 1.48749 / 70.2 | element 1 |
| 2 | -182.207 | 0.15 | air |  |
| 3 | 26.543 | 4.9 | 1.497 / 81.5 | element 2 |
| 4 | 69.879 | 8.69 | air |  |
| 5 | 17.054 | 5 | 1.48749 / 70.2 | element 3 |
| 6 | 114.666 | 1 | 1.8061 / 33.3 | element 4 |
| 7 | 14.915 | d7 | air |  |
| 8 | 51.297 | 0.6 | 1.83481 / 42.7 | element 5 |
| 9 | 9.031 | 4.6 | air |  |
| 10 | -12.251 | 0.5 | 1.48749 / 70.2 | element 6 |
| 11 | 14.567 | 1.3 | 1.85478 / 24.8 | element 7 |
| 12 | 389.773 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 13.353 | 3.5 | 1.6935 / 53.2 | element 8, asphere |
| 15 | -25.58 | 1.76 | air | asphere |
| 16 | 109.64 | 0.6 | 1.85478 / 24.8 | element 9 |
| 17 | 7.9 | 4.5 | 1.6968 / 55.5 | element 10 |
| 18 | -19.963 | d18 | air |  |
| 19 | 164.928 | 2.2 | 1.94595 / 18 | element 11 |
| 20 | -9.878 | 0.5 | 1.91082 / 35.3 | element 12 |
| 21 | 8.406 | d21 | air |  |
| 22 | 12.81 | 2.6 | 1.48749 / 70.2 | element 13 |
| 23 | -16.683 | 2 | air |  |
| 24 | infinity | 2.34 | 1.51633 / 64.1 |  |
| 25 | infinity | 3.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -0.336653 | -4.89021E-05 | 5.99943E-07 | -2.26933E-09 | 2.62646E-11 |
| 15 | 0 | 1.25621E-04 | 1.19175E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.86 | mm | 0.0714 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.84 | mm | 0.0274 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 9.54 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 45.54 | mm | 0.182 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.84 | mm | 0.0274 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.77 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 85.85 | mm | 0.343 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.84 | mm | 0.0429 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.0 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
