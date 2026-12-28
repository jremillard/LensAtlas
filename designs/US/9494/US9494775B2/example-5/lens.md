# Zoom lens, 14 elements, 12.84 to 60.62 mm, f/2.06 to 4.02

- lens: US9494775B2/example-5
- source: US9494775B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.84 to 60.62
- f_number: 2.06 to 4.02
- half_field_deg: 35.53 to 10.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 6 aspheric surfaces. The focal length is 12.84 to 60.62
mm at f/2.06 to 4.02, with a half field of 35.53 to 10.51 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d21 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 12.84 | 2.06 | 35.53 | 0.96 | 23.06 | 2.25 | 1.67 | 4.37 | 3.06 |
| 2 | 22.86 | 3.5 | 24.59 | 6.59 | 11.02 | 2.34 | 3.29 | 4.44 | 8.42 |
| 3 | 60.62 | 4.02 | 10.51 | 18.45 | 0.43 | 1.34 | 9.82 | 12.37 | 8.43 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.064 | 1.1 | 1.92286 / 18.9 | element 1 |
| 2 | 29.007 | 5.54 | 1.7725 / 49.6 | element 2 |
| 3 | 302.701 | d3 | air |  |
| 4 | 2065.777 | 0.75 | 1.91082 / 35.3 | element 3 |
| 5 | 12.734 | 6.03 | air |  |
| 6 | -29.048 | 0.62 | 1.713 / 53.9 | element 4 |
| 7 | 61.331 | 0.06 | air |  |
| 8 | 37.169 | 2.16 | 1.95906 / 17.5 | element 5 |
| 9 | -193.107 | d9 | air |  |
| 10 | infinity | -0.1 | air |  |
| 11 | 19.443 | 3.38 | 1.76802 / 49.2 | element 6, asphere |
| 12 | -92.597 | 0.1 | air | asphere |
| 13 | 12.045 | 3.15 | 1.48749 / 70.2 | element 7 |
| 14 | 21.258 | 0.55 | 2.00069 / 25.5 | element 8 |
| 15 | 11.484 | 4.29 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 21.182 | 1.93 | 1.6935 / 53.2 | element 9, asphere |
| 18 | 1853.191 | 0.81 | air | asphere |
| 19 | -30.616 | 0.65 | 1.80518 / 25.4 | element 10 |
| 20 | 160.165 | 3.05 | 1.48749 / 70.2 | element 11 |
| 21 | -15.148 | d21 | air |  |
| 22 | 66.752 | 1.41 | 1.834 / 37.2 | element 12 |
| 23 | 192.302 | 1.76 | air |  |
| 24 | -14.629 | 0.7 | 1.85135 / 40.1 | element 13, asphere |
| 25 | -99.212 | d25 | air | asphere |
| 26 | 37.77 | 3.67 | 1.91082 / 35.3 | element 14 |
| 27 | -280.579 | d27 | air |  |
| 28 | infinity | 1.03 | 1.51633 / 64.1 |  |
| 29 | infinity | 3.66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -0.0780525 | -1.88569E-05 | 2.09651E-08 | 0 |
| 12 | 0 | 7.95782E-07 | 4.55832E-08 | 0 |
| 17 | 0 | 1.85119E-05 | 5.10787E-07 | 8.31057E-09 |
| 18 | 0 | 5.86535E-05 | 7.68295E-07 | 1.04881E-08 |
| 24 | 0 | 3.65015E-05 | 1.92219E-06 | -2.2173E-08 |
| 25 | 0 | 3.66014E-05 | 1.05756E-06 | -1.38498E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.84 | mm | 0.0514 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.4 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.53 deg, position 1 | 9.17 | mm | 0.183 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 22.86 | mm | 0.0914 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.76 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.59 deg, position 2 | 10.46 | mm | 0.209 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 60.62 | mm | 0.242 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.76 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.51 deg, position 3 | 11.25 | mm | 0.225 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 7.85012), `ih_2` (calculated 9.84669): the printed height
  is that without distortion.
