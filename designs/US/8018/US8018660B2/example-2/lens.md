# Zoom lens, 11 elements, 4.42 to 52.51 mm, f/2 to 3.2

- lens: US8018660B2/example-2
- source: US8018660B2
- example: Numerical Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.42 to 52.51
- f_number: 2 to 3.2
- half_field_deg: 26.96 to 2.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 11 elements and one aspheric surface. The focal length is 4.42 to 52.51
mm at f/2 to 3.2, with a half field of 26.96 to 2.45 degrees. The table gives 3 positions.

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
| 1 | 4.42 | 2 | 26.96 | 0.7 | 16.94 | 4.29 | 6.45 |
| 2 | 21.36 | 2.76 | 6.01 | 15.25 | 5.97 | 2.12 | 8.63 |
| 3 | 52.51 | 3.2 | 2.45 | 19.45 | 2.63 | 6.85 | 3.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.416 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 20.944 | 4.18 | 1.60311 / 60.6 | element 2 |
| 3 | -9330.579 | 0.18 | air |  |
| 4 | 20.158 | 2.83 | 1.713 / 53.9 | element 3 |
| 5 | 57.829 | d5 | air |  |
| 6 | 38.906 | 0.6 | 1.883 / 40.8 | element 4 |
| 7 | 4.766 | 2.15 | air |  |
| 8 | -18.473 | 0.5 | 1.86254 / 41.4 | element 5 |
| 9 | 16.399 | 0.41 | air |  |
| 10 | 10.453 | 1.62 | 1.92286 / 18.9 | element 6 |
| 11 | 215.693 | d11 | air |  |
| 12 | 7.572 | 2.3 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -45.145 | 1 | air |  |
| 14 | infinity | 1.7 | air | stop |
| 15 | 23.972 | 0.5 | 1.84666 / 23.8 | element 8 |
| 16 | 7.244 | 0.8 | air |  |
| 17 | 25.104 | 1.3 | 1.48749 / 70.2 | element 9 |
| 18 | -24.604 | d18 | air |  |
| 19 | 11.22 | 1.65 | 1.883 / 40.8 | element 10 |
| 20 | -31.419 | 0.45 | 2.14352 / 17.8 | element 11 |
| 21 | -2058.495 | d21 | air |  |
| 22 | infinity | 1.5 | 1.544 / 60 |  |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0.241274 | -3.87279E-04 | -2.78067E-06 | -1.05141E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.42 | mm | 0.0177 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.42 | mm | 0.0337 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 26.96 deg, position 1 | 2.25 | mm | 0.045 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 21.36 | mm | 0.0854 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.01 deg, position 2 | 2.25 | mm | 0.045 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 52.51 | mm | 0.21 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.87 | mm | 0.0263 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.45 deg, position 3 | 2.25 | mm | 0.045 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.14971): the printed height is that without distortion.
