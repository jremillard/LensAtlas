# Zoom lens, 13 elements, 5.13 to 5.83 mm, f/3.4 to 3.62

- lens: US8649105B2/example-1
- source: US8649105B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.13 to 5.83
- f_number: 3.4 to 3.62
- half_field_deg: 33.31 to 30.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 13 elements and 4 aspheric surfaces. The focal length is 5.13 to 5.83 mm
at f/3.4 to 3.62, with a half field of 33.31 to 30.9 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d24 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.4 | 33.31 | 0.6 | 6.02 | 13.66 | 1.48 | 7.17 | 7.9 |
| 2 | 11.5 | 4.69 | 18.62 | 4.17 | 3.54 | 6.22 | 8.92 | 9.28 | 5.78 |
| 3 | 48.74 | 5.74 | 4.55 | 15.48 | 1.06 | 0.3 | 14.84 | 9.85 | 5.21 |
| 4 | 36.04 | 5.27 | 6.14 | 13.88 | 1.31 | 0.65 | 14.49 | 6.83 | 8.24 |
| 5 | 5.83 | 3.62 | 30.9 | 0.89 | 5.52 | 12.36 | 2.78 | 7.92 | 7.15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.069 | 1 | 1.84666 / 23.9 | element 1 |
| 2 | 19.659 | 4 | 1.60311 / 60.6 | element 2 |
| 3 | 120.229 | 0.1 | air |  |
| 4 | 20.434 | 2.5 | 1.6968 / 55.5 | element 3 |
| 5 | 73.395 | d5 | air |  |
| 6 | 327.566 | 0.8 | 1.84954 / 40.1 | element 4 |
| 7 | 5.888 | 4 | air | asphere |
| 8 | -12.349 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 45.742 | 0.1 | air |  |
| 10 | 22.231 | 2.1 | 1.94595 / 18 | element 6 |
| 11 | -23.709 | d11 | air |  |
| 12 | infinity | 8.5 | 1.834 / 37.2 |  |
| 13 | infinity | 0.8 | air |  |
| 14 | -16.68 | 0.6 | 1.80518 / 25.4 | element 7 |
| 15 | -23.146 | d15 | air |  |
| 16 | 9.602 | 2.3 | 1.55332 / 71.7 | element 8, asphere |
| 17 | -39.48 | 1 | air | asphere |
| 18 | infinity | 1 | air | stop |
| 19 | 11.792 | 0.7 | 1.84666 / 23.9 | element 9 |
| 20 | 7.863 | 0.7 | air |  |
| 21 | 28.35 | 2 | 1.55332 / 71.7 | element 10, asphere |
| 22 | -7.457 | 0.6 | 1.7725 / 49.6 | element 11 |
| 23 | -16.922 | 0.35 | air |  |
| 24 | infinity | d24 | air |  |
| 25 | -23.266 | 0.7 | 1.48749 / 70.2 | element 12 |
| 26 | 57.732 | d26 | air |  |
| 27 | 15.839 | 2.6 | 1.48749 / 70.2 | element 13 |
| 28 | -30.026 | d28 | air |  |
| 29 | infinity | 1 | 1.51633 / 64.1 |  |
| 30 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | -0.171269 | -2.50781E-05 | 0 | 0 |
| 16 | -1.71698 | 9.69184E-05 | -1.0104E-06 | 1.76003E-08 |
| 17 | 17.979 | 5.87754E-06 | 0 | 0 |
| 21 | 6.18823 | -7.36522E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.56 | mm | 0.0382 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.31 deg, position 1 | 3.37 | mm | 0.0674 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.44 | mm | 0.0298 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.62 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 48.74 | mm | 0.195 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.87 | mm | 0.0275 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.55 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 36.04 | mm | 0.144 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 9.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 6.14 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 5.83 | mm | 0.0233 | printed | TABLE-US-00001 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 8.81 | mm | 0.0352 | printed | TABLE-US-00001 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 30.9 deg, position 5 | 3.49 | mm | 0.0698 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 3.00464), `ih_2` (calculated 3.77872), `ih_5` (calculated
  3.1727): the printed height is that without distortion.
