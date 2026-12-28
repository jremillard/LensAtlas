# Zoom lens, 11 elements, 3.5 to 130 mm, f/1.44 to 4.45

- lens: US7616386B2/example-6
- source: US7616386B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.5 to 130
- f_number: 1.44 to 4.45
- half_field_deg: 32.51 to 1.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image-pickup apparatus". It has
11 elements and 2 aspheric surfaces. The focal length is 3.5 to 130 mm at f/1.44 to 4.45, with a
half field of 32.51 to 1.07 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 3.5003 | 1.44 | 32.51 | 0.65 | 24.65644 | 13.94613 | 6.00607 |
| 2 | 13.6219 | 2.18 | 9.38 | 14.36067 | 10.94577 | 7.49367 | 12.45854 |
| 3 | 129.9995 | 4.45 | 1.07 | 23.1265 | 2.17994 | 17.25271 | 2.6995 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.17511 | 1.45 | 2.18 / 30 | element 1 |
| 2 | 24.00867 | 5.8 | 1.83 / 59 | element 2 |
| 3 | 237.51436 | 0.15 | air |  |
| 4 | 24.05337 | 3.5 | 1.83 / 55.5 | element 3 |
| 5 | 68.08192 | d5 | air |  |
| 6 | 24.47196 | 0.7 | 2.0033 / 28.3 | element 4 |
| 7 | 4.62238 | 2.65 | air |  |
| 8 | -16.14275 | 0.55 | 1.882997 / 40.8 | element 5 |
| 9 | 36.29418 | 0.45 | air |  |
| 10 | 9.84248 | 2.3 | 1.92286 / 18.9 | element 6 |
| 11 | -31.05346 | 0.19625 | air |  |
| 12 | -17.3744 | 0.5 | 1.772499 / 49.6 | element 7 |
| 13 | 18.8544 | d13 | air |  |
| 14 | infinity | 0.6 | air | stop |
| 15 | 11.58017 | 5.5 | 1.6935 / 53.2 | element 8, asphere |
| 16 | -18.33363 | 0.15 | air | asphere |
| 17 | 67.16966 | 0.8 | 1.84666 / 23.9 | element 9 |
| 18 | 12.28976 | d18 | air |  |
| 19 | 14.60839 | 3.85 | 1.517417 / 52.4 | element 10 |
| 20 | -7.46088 | 0.5 | 1.84666 / 23.9 | element 11 |
| 21 | -12.39644 | d21 | air |  |
| 22 | infinity | 2.5 | 1.51633 / 64.1 |  |
| 23 | infinity | 2.59528 | air | to the image |

Materials are index / Abbe number.

| surface | K | A5 | A7 | A9 | A11 | A13 |
|---|---|---|---|---|---|---|
| 15 | -0.87547 | -1.50137E-07 | -9.41021E-08 | 4.38545E-09 | -4.74233E-11 | 4.76488E-14 |
| 16 | -10.6523 | -4.77242E-06 | 2.5806E-07 | -2.61728E-09 | -6.1595E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.5003 | mm | 0.014 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.2501 | mm | 0.041 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.51 deg, position 1 | 2.25 | mm | 0.045 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 13.6219 | mm | 0.0545 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 16.7025 | mm | 0.0668 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.38 deg, position 2 | 2.25 | mm | 0.045 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 129.9995 | mm | 0.52 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.9435 | mm | 0.065 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.07 deg, position 3 | 2.25 | mm | 0.045 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.15092): the printed height is that without distortion.
- **Doubtful value** `ih_3` (calculated 2.45315): the printed height may be that of the image
  sensor, or a rounded field angle.
