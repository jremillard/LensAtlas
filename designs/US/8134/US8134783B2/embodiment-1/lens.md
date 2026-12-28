# Zoom lens, 11 elements, 4.25 to 62.97 mm, f/1.85 to 3.09

- lens: US8134783B2/embodiment-1
- source: US8134783B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.25 to 62.97
- f_number: 1.85 to 3.09
- half_field_deg: 27.88 to 2.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the zoom lens system". It has 11 elements and 2 aspheric surfaces. The focal length is
4.25 to 62.97 mm at f/1.85 to 3.09, with a half field of 27.88 to 2.05 degrees. The table gives 3
positions.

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
| 1 | 4.25 | 1.85 | 27.88 | 0.65 | 19.58 | 6.14 | 6.77 |
| 2 | 22.44 | 2.76 | 5.73 | 14.91 | 5.32 | 2.25 | 10.67 |
| 3 | 62.97 | 3.09 | 2.05 | 19.41 | 0.82 | 8.59 | 4.33 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.859 | 1.15 | 1.84666 / 26.8 | element 1 |
| 2 | 20.643 | 4.65 | 1.603 / 65.4 | element 2 |
| 3 | -520.777 | 0.2 | air |  |
| 4 | 19.644 | 3.31 | 1.6968 / 55.5 | element 3 |
| 5 | 61.808 | d5 | air |  |
| 6 | 48.145 | 0.6 | 1.883 / 40.8 | element 4 |
| 7 | 5.099 | 2.3 | air |  |
| 8 | -22.405 | 0.6 | 1.7725 / 49.6 | element 5 |
| 9 | 12.593 | 0.5 | air |  |
| 10 | 10.103 | 1.47 | 1.92286 / 18.9 | element 6 |
| 11 | 50.485 | d11 | air |  |
| 12 | 10.014 | 2.51 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -156.394 | 1.4 | air |  |
| 14 | infinity | 2.3 | air | stop |
| 15 | 35.107 | 0.6 | 1.84666 / 23.8 | element 8 |
| 16 | 9.989 | 0.15 | air |  |
| 17 | 11.008 | 1.85 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -94.159 | d18 | air |  |
| 19 | 15.838 | 1.73 | 1.804 / 46.6 | element 10 |
| 20 | -18.707 | 0.55 | 1.92286 / 18.9 | element 11 |
| 21 | -54.476 | d21 | air |  |
| 22 | infinity | 1 | 1.51633 / 64.1 |  |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | -0.885802 | 3.56682E-05 | -3.42001E-07 | 5.21683E-09 |
| 17 | -0.0329557 | -2.10744E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.25 | mm | 0.017 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.43 | mm | 0.0337 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 27.88 deg, position 1 | 2.25 | mm | 0.045 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 22.44 | mm | 0.0898 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.33 | mm | 0.0493 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.73 deg, position 2 | 2.25 | mm | 0.045 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 62.97 | mm | 0.252 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.99 | mm | 0.0315 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.05 deg, position 3 | 2.25 | mm | 0.045 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.15343): the printed height is that without distortion.
