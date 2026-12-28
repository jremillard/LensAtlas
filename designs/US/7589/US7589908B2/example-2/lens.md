# Zoom lens, 11 elements, 5 to 68.7 mm, f/1.85 to 3

- lens: US7589908B2/example-2
- source: US7589908B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 68.7
- f_number: 1.85 to 3
- half_field_deg: 28.2 to 2.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 5 to 68.7 mm at f/1.85 to
3, with a half field of 28.2 to 2.23 degrees. The table gives 3 positions.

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
| 1 | 5 | 1.85 | 28.2 | 0.75 | 19.33 | 7.71 | 5.44 |
| 2 | 23.59 | 2.7 | 6.48 | 14.53 | 5.55 | 2.86 | 10.3 |
| 3 | 68.7 | 3 | 2.23 | 19.37 | 0.7 | 10.36 | 2.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.365 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 21.206 | 4.9 | 1.60311 / 60.6 | element 2 |
| 3 | -905.732 | 0.2 | air |  |
| 4 | 19.948 | 3.25 | 1.60311 / 60.6 | element 3 |
| 5 | 56.239 | d5 | air |  |
| 6 | 59.921 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 5.627 | 2.3 | air |  |
| 8 | -18.93 | 0.6 | 1.7725 / 49.6 | element 5 |
| 9 | 13.123 | 0.73 | air |  |
| 10 | 11.845 | 1.4 | 1.92286 / 18.9 | element 6 |
| 11 | 88.886 | d11 | air |  |
| 12 | 9.223 | 2.6 | 1.58313 / 59.4 | element 7, asphere |
| 13 | 614.034 | 1.3 | air |  |
| 14 | infinity | 2.2 | air | stop |
| 15 | 127.18 | 0.6 | 1.76182 / 26.5 | element 8 |
| 16 | 10.13 | 0.32 | air |  |
| 17 | 11.718 | 2.1 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -30.178 | d18 | air |  |
| 19 | 14.871 | 2.3 | 1.6968 / 55.5 | element 10 |
| 20 | -18.738 | 0.6 | 1.84666 / 23.9 | element 11 |
| 21 | -72.687 | d21 | air |  |
| 22 | infinity | 2.1 | 1.51633 / 64.1 |  |
| 23 | infinity | 1.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | -0.329687 | -3.30543E-05 | -5.72043E-07 | 6.00834E-09 |
| 17 | -2.09746 | -4.52812E-05 | -4.39745E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.27 | mm | 0.0331 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 28.2 deg, position 1 | 2.68 | mm | 0.0536 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 23.59 | mm | 0.0944 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.13 | mm | 0.0525 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.48 deg, position 2 | 2.68 | mm | 0.0536 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 68.7 | mm | 0.275 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.63 | mm | 0.0344 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.23 deg, position 3 | 2.68 | mm | 0.0536 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.57491): the printed height is that without distortion.
