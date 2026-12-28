# Zoom lens, 5 elements, 2.89 to 8.86 mm, f/1.65 to 2.8

- lens: US9557544B2/example-2
- source: US9557544B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.89 to 8.86
- f_number: 1.65 to 2.8
- half_field_deg: 36.1 to 10.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including zoom lens". It has 5 elements and 2 aspheric surfaces. The focal length is 2.89 to 8.86 mm
at f/1.65 to 2.8, with a half field of 36.1 to 10.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d5 | d11 |
|---|---|---|---|---|---|---|
| 1 | 2.89 | 1.65 | 36.1 | 6.73 | 5.92 | 4.11 |
| 2 | 5.1 | 2.07 | 18.3 | 2.45 | 3.73 | 6.3 |
| 3 | 8.86 | 2.8 | 10.2 | 2.59 | 0 | 10.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.979 | 0.5 | 1.83481 / 42.7 | element 1 |
| 2 | 5.971 | 0.52 | air |  |
| 3 | 6.392 | 1.11 | 2.10205 / 16.8 | element 2 |
| 4 | 9.351 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 4.279 | 2.38 | 1.58313 / 59.4 | element 3, asphere |
| 7 | -48.85 | 0.25 | air | asphere |
| 8 | 13.046 | 0.5 | 1.84666 / 23.9 | element 4 |
| 9 | 4 | 0.48 | air |  |
| 10 | 5.967 | 1.96 | 1.713 / 53.9 | element 5 |
| 11 | -15.011 | d11 | air |  |
| 12 | infinity | 1.6 | 1.51 / 60 |  |
| 13 | infinity | 1.22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.214873 | -9.10884E-04 | 3.26896E-05 | -6.86925E-06 | 1.41488E-07 |
| 7 | 0 | 5.26521E-04 | 1.07717E-04 | -2.31364E-05 | 1.15326E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.89 | mm | 0.0116 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.39 | mm | 0.0256 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.1 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 5.1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.58 | mm | 0.0343 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.3 deg, position 2 | 1.58 | mm | 0.0316 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 8.86 | mm | 0.0354 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.31 | mm | 0.0492 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.2 deg, position 3 | 1.58 | mm | 0.0316 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
