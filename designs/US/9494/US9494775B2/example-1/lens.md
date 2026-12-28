# Zoom lens, 14 elements, 12.85 to 60.77 mm, f/2.06 to 4.2

- lens: US9494775B2/example-1
- source: US9494775B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.85 to 60.77
- f_number: 2.06 to 4.2
- half_field_deg: 35.5 to 10.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 6 aspheric surfaces. The focal length is 12.85 to 60.77
mm at f/2.06 to 4.2, with a half field of 35.5 to 10.49 degrees. The table gives 3 positions.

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
| 1 | 12.85 | 2.06 | 35.5 | 1.05 | 22.76 | 2.03 | 1.92 | 3.93 | 3.25 |
| 2 | 22.91 | 3.5 | 24.54 | 6.35 | 10.72 | 2.08 | 3.76 | 3.97 | 8.27 |
| 3 | 60.77 | 4.2 | 10.49 | 17.19 | 0.42 | 1.3 | 9.74 | 12.94 | 8.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.573 | 1.1 | 1.92286 / 18.9 | element 1 |
| 2 | 27.262 | 5 | 1.7725 / 49.6 | element 2 |
| 3 | 212.415 | d3 | air |  |
| 4 | 688.425 | 0.75 | 1.91082 / 35.3 | element 3 |
| 5 | 12.641 | 6.11 | air |  |
| 6 | -31.8 | 0.62 | 1.713 / 53.9 | element 4 |
| 7 | 43.958 | 0.06 | air |  |
| 8 | 30.719 | 2.26 | 1.95906 / 17.5 | element 5 |
| 9 | -2714.007 | d9 | air |  |
| 10 | infinity | -0.1 | air |  |
| 11 | 17.866 | 3.4 | 1.76802 / 49.2 | element 6, asphere |
| 12 | -197.635 | 0.34 | air | asphere |
| 13 | 12.234 | 3.15 | 1.48749 / 70.2 | element 7 |
| 14 | 22.683 | 0.55 | 2.00069 / 25.5 | element 8 |
| 15 | 11.111 | 4.71 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 15.821 | 2.03 | 1.6935 / 53.2 | element 9, asphere |
| 18 | 68.004 | 0.8 | air | asphere |
| 19 | -65 | 0.65 | 1.80518 / 25.4 | element 10 |
| 20 | 56.23 | 3.05 | 1.48749 / 70.2 | element 11 |
| 21 | -17.207 | d21 | air |  |
| 22 | 62.045 | 1.41 | 1.834 / 37.2 | element 12 |
| 23 | 248.502 | 2 | air |  |
| 24 | -18.164 | 0.7 | 1.85135 / 40.1 | element 13, asphere |
| 25 | 61.856 | d25 | air | asphere |
| 26 | 31.261 | 3.8 | 1.91082 / 35.3 | element 14 |
| 27 | -236.639 | d27 | air |  |
| 28 | infinity | 1 | 1.51633 / 64.1 |  |
| 29 | infinity | 3.43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0.27394 | -3.21257E-05 | -2.27136E-08 | 0 |
| 12 | 0 | -8.68566E-06 | 8.42296E-08 | 0 |
| 17 | 0 | -3.81853E-06 | 5.53546E-07 | 8.7465E-09 |
| 18 | 0 | 5.86535E-05 | 7.68295E-07 | 1.04881E-08 |
| 24 | 0 | 4.42459E-05 | 1.40797E-06 | -1.95999E-08 |
| 25 | 0 | 5.16516E-05 | 7.56329E-07 | -1.18781E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.85 | mm | 0.0514 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.33 | mm | 0.0293 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.5 deg, position 1 | 9.17 | mm | 0.183 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 22.91 | mm | 0.0916 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.35 | mm | 0.0494 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.54 deg, position 2 | 10.46 | mm | 0.209 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 60.77 | mm | 0.243 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.38 | mm | 0.0495 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.49 deg, position 3 | 11.25 | mm | 0.225 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 7.86317), `ih_2` (calculated 9.80593): the printed height
  is that without distortion.
