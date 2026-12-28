# Zoom lens, 15 elements, 12.84 to 60.72 mm, f/2.06 to 4

- lens: US9753262B2/example-8
- source: US9753262B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.84 to 60.72
- f_number: 2.06 to 4
- half_field_deg: 35.53 to 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus having the
same". It has 15 elements and 6 aspheric surfaces. The focal length is 12.84 to 60.72 mm at f/2.06
to 4, with a half field of 35.53 to 10.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d21 | d23 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 12.84 | 2.06 | 35.53 | 0.97 | 22.7 | 1.79 | 1 | 1.6 | 4.51 | 2.43 |
| 2 | 22.9 | 3.5 | 24.55 | 7.15 | 10.6 | 2.24 | 1.54 | 3.01 | 4.62 | 7.31 |
| 3 | 60.72 | 4 | 10.5 | 20.08 | 0.37 | 1.49 | 4.01 | 4.89 | 15.16 | 8.21 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.934 | 1.1 | 1.92286 / 18.9 | element 1 |
| 2 | 32.95 | 4.75 | 1.7725 / 49.6 | element 2 |
| 3 | 580.069 | d3 | air |  |
| 4 | -513.829 | 0.75 | 1.91082 / 35.3 | element 3 |
| 5 | 13.265 | 5.83 | air |  |
| 6 | -29.292 | 0.62 | 1.713 / 53.9 | element 4 |
| 7 | 64.06 | 0.06 | air |  |
| 8 | 38.538 | 2.2 | 1.95906 / 17.5 | element 5 |
| 9 | -161.691 | d9 | air |  |
| 10 | infinity | -0.1 | air |  |
| 11 | 19.565 | 3.4 | 1.76802 / 49.2 | element 6, asphere |
| 12 | -158.134 | 0.1 | air | asphere |
| 13 | 11.551 | 3.15 | 1.48749 / 70.2 | element 7 |
| 14 | 19.661 | 0.55 | 2.00069 / 25.5 | element 8 |
| 15 | 10.935 | 5.29 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 16.975 | 2.1 | 1.6935 / 53.2 | element 9, asphere |
| 18 | 137.85 | 0.89 | air | asphere |
| 19 | -172.312 | 0.65 | 1.8165 / 24.2 | element 10 |
| 20 | 45.566 | 3.05 | 1.48749 / 70.2 | element 11 |
| 21 | -17.026 | d21 | air |  |
| 22 | -23.91 | 0.5 | 1.65503 / 31 | element 12 |
| 23 | -60.232 | d23 | air |  |
| 24 | 145.122 | 1.41 | 1.97421 / 19.8 | element 13 |
| 25 | 518.995 | 1.13 | air |  |
| 26 | -24.712 | 0.7 | 1.85135 / 40.1 | element 14, asphere |
| 27 | 75.92 | d27 | air | asphere |
| 28 | 26.187 | 3.5 | 1.91082 / 35.3 | element 15 |
| 29 | 200 | d29 | air |  |
| 30 | infinity | 1.55 | 1.51633 / 64.1 |  |
| 31 | infinity | 3.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0.373281 | -2.87469E-05 | -1.43879E-09 | 0 |
| 12 | 0 | -7.10544E-06 | 7.21597E-08 | 0 |
| 17 | 0 | 5.01704E-06 | 5.36124E-07 | 9.06625E-09 |
| 18 | 0 | 5.86535E-05 | 7.68295E-07 | 1.04881E-08 |
| 26 | 0 | 2.29362E-05 | 1.01746E-06 | -1.39431E-08 |
| 27 | 0 | 5.25145E-05 | 5.24511E-07 | -8.63217E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.84 | mm | 0.0514 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.77 | mm | 0.0271 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.53 deg, position 1 | 9.17 | mm | 0.183 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 22.9 | mm | 0.0916 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.65 | mm | 0.0466 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.55 deg, position 2 | 10.46 | mm | 0.209 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 60.72 | mm | 0.243 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.55 | mm | 0.0502 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.5 deg, position 3 | 11.25 | mm | 0.225 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 7.86299), `ih_2` (calculated 9.8656): the printed height is
  that without distortion.
