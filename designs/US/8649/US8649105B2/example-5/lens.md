# Zoom lens, 12 elements, 5.13 to 5.87 mm, f/3.31 to 3.56

- lens: US8649105B2/example-5
- source: US8649105B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.13 to 5.87
- f_number: 3.31 to 3.56
- half_field_deg: 33.32 to 30.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 12 elements and 4 aspheric surfaces. The focal length is 5.13 to 5.87 mm
at f/3.31 to 3.56, with a half field of 33.32 to 30.73 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d22 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.31 | 33.32 | 0.6 | 6.01 | 14.35 | 2.33 | 6.15 | 7.59 |
| 2 | 11.92 | 4.77 | 18.01 | 3.91 | 3.51 | 6.45 | 10.24 | 8.95 | 4.79 |
| 3 | 48.74 | 5.74 | 4.55 | 14.73 | 1.01 | 0.18 | 16.5 | 8.7 | 5.04 |
| 4 | 36.08 | 5.24 | 6.13 | 13.2 | 1.26 | 0.56 | 16.13 | 5.8 | 7.95 |
| 5 | 5.87 | 3.56 | 30.73 | 0.85 | 5.51 | 12.93 | 3.75 | 7 | 6.74 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.478 | 1 | 1.84666 / 23.9 | element 1 |
| 2 | 19.812 | 4 | 1.60311 / 60.6 | element 2 |
| 3 | 134.71 | 0.1 | air |  |
| 4 | 20.564 | 2.5 | 1.6968 / 55.5 | element 3 |
| 5 | 83.141 | d5 | air |  |
| 6 | 289.256 | 0.8 | 1.84954 / 40.1 | element 4 |
| 7 | 5.736 | 3.8 | air | asphere |
| 8 | -11.857 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 38.221 | 0.1 | air |  |
| 10 | 18.923 | 1.8 | 1.94595 / 18 | element 6 |
| 11 | -33.26 | d11 | air |  |
| 12 | infinity | 8.3 | 1.834 / 37.2 |  |
| 13 | infinity | d13 | air |  |
| 14 | 9.42 | 2.3 | 1.55332 / 71.7 | element 7, asphere |
| 15 | -49.606 | 1 | air | asphere |
| 16 | infinity | 1 | air | stop |
| 17 | 12.186 | 0.7 | 1.84666 / 23.9 | element 8 |
| 18 | 7.627 | 0.7 | air |  |
| 19 | 23.586 | 2 | 1.55332 / 71.7 | element 9, asphere |
| 20 | -7.223 | 0.6 | 1.7725 / 49.6 | element 10 |
| 21 | -16.344 | 0.35 | air |  |
| 22 | infinity | d22 | air |  |
| 23 | -22.182 | 0.7 | 1.48749 / 70.2 | element 11 |
| 24 | 69.843 | d24 | air |  |
| 25 | 15.144 | 2.6 | 1.48749 / 70.2 | element 12 |
| 26 | -28.336 | d26 | air |  |
| 27 | infinity | 1 | 1.51633 / 64.1 |  |
| 28 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | -0.025613 | -4.70562E-05 | 0 | 0 |
| 14 | -1.5662 | 1.20103E-04 | -1.26808E-06 | 5.13438E-08 |
| 15 | 20.0477 | 4.31458E-05 | 0 | 0 |
| 19 | 11.1736 | -6.85687E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.75 | mm | 0.035 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.32 deg, position 1 | 3.37 | mm | 0.0674 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 11.92 | mm | 0.0477 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.95 | mm | 0.0238 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.01 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 48.74 | mm | 0.195 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.2 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.55 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_4 | focal length | position 4 | 36.08 | mm | 0.144 | printed | TABLE-US-00005 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 9.1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 6.13 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_5 | focal length | position 5 | 5.87 | mm | 0.0235 | printed | TABLE-US-00005 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 7.9 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 30.73 deg, position 5 | 3.49 | mm | 0.0698 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.95865), `ih_2` (calculated 3.77388), `ih_5` (calculated
  3.13433): the printed height is that without distortion.
