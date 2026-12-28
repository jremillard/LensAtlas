# Zoom lens, 11 elements, 4.67 to 68.2 mm, f/1.85 to 3.3

- lens: US7589908B2/example-3
- source: US7589908B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.67 to 68.2
- f_number: 1.85 to 3.3
- half_field_deg: 29.86 to 2.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 4.67 to 68.2 mm at f/1.85
to 3.3, with a half field of 29.86 to 2.25 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.67 | 1.85 | 29.86 | 0.7 | 19.02 | 8.02 | 4.59 |
| 2 | 22.19 | 2.95 | 6.89 | 14.25 | 5.47 | 3.27 | 9.34 |
| 3 | 68.2 | 3.3 | 2.25 | 19.01 | 0.7 | 10.75 | 1.86 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.914 | 1.15 | 1.84666 / 23.9 | element 1 |
| 2 | 21.357 | 4.9 | 1.60311 / 60.6 | element 2 |
| 3 | -798.513 | 0.18 | air |  |
| 4 | 20.011 | 3.05 | 1.6968 / 55.5 | element 3 |
| 5 | 57.339 | d5 | air |  |
| 6 | 53.625 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 5.288 | 2.25 | air |  |
| 8 | -17.244 | 0.6 | 1.788 / 47.4 | element 5 |
| 9 | 14.154 | 0.6 | air |  |
| 10 | 11.629 | 1.4 | 1.92286 / 18.9 | element 6 |
| 11 | 108.219 | d11 | air |  |
| 12 | 9.466 | 2.8 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -54.703 | 1.2 | air | asphere |
| 14 | infinity | 2.1 | air | stop |
| 15 | 52.536 | 0.6 | 1.80518 / 25.4 | element 8 |
| 16 | 9.082 | 0.3 | air |  |
| 17 | 14.702 | 1.6 | 1.6968 / 55.5 | element 9 |
| 18 | -40.832 | d18 | air |  |
| 19 | 13.434 | 2 | 1.6968 / 55.5 | element 10 |
| 20 | -15.798 | 0.55 | 1.80518 / 25.4 | element 11 |
| 21 | -72.463 | d21 | air |  |
| 22 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 23 | infinity | 1.76 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | -0.205475 | -5.07587E-05 | -6.8714E-07 | 1.11739E-08 |
| 13 | -63.2108 | 6.09935E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.67 | mm | 0.0187 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.34 | mm | 0.0294 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 29.86 deg, position 1 | 2.68 | mm | 0.0536 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 22.19 | mm | 0.0888 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.09 | mm | 0.0484 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.89 deg, position 2 | 2.68 | mm | 0.0536 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 68.2 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.61 | mm | 0.0341 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.25 deg, position 3 | 2.68 | mm | 0.0536 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.56414): the printed height is that without distortion.
