# Zoom lens, 12 elements, 4.1 to 64 mm, f/1.85 to 3

- lens: US7589908B2/example-8
- source: US7589908B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.1 to 64
- f_number: 1.85 to 3
- half_field_deg: 33.18 to 2.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 4.1 to 64 mm at f/1.85 to
3, with a half field of 33.18 to 2.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.1 | 1.85 | 33.18 | 0.7 | 20.12 | 1 | 7.75 | 2.63 |
| 2 | 15.42 | 2.7 | 9.86 | 12.68 | 5.03 | 4.1 | 1.83 | 8.56 |
| 3 | 64 | 3 | 2.4 | 19.87 | 0.7 | 4.22 | 8.44 | 1.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.506 | 1.1 | 1.84666 / 23.9 | element 1 |
| 2 | 20.951 | 4.5 | 1.48749 / 70.2 | element 2 |
| 3 | -564.191 | 0.18 | air |  |
| 4 | 20.521 | 3.05 | 1.6968 / 55.5 | element 3 |
| 5 | 69.656 | d5 | air |  |
| 6 | 55.663 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 5.235 | 2.4 | air |  |
| 8 | -15.762 | 0.6 | 1.713 / 53.9 | element 5 |
| 9 | 14.766 | 0.6 | air |  |
| 10 | 11.57 | 1.4 | 1.94595 / 18 | element 6 |
| 11 | 55.212 | d11 | air |  |
| 12 | 10.149 | 2.9 | 1.48749 / 70.2 | element 7, asphere |
| 13 | -23.214 | 1.3 | air | asphere |
| 14 | infinity | 2.2 | air | stop |
| 15 | 512.617 | 0.6 | 1.80518 / 25.4 | element 8 |
| 16 | 13.042 | 0.3 | air |  |
| 17 | 38.054 | 1.6 | 1.6968 / 55.5 | element 9 |
| 18 | -19.816 | d18 | air |  |
| 19 | 20.525 | 1.2 | 1.48749 / 70.2 | element 10 |
| 20 | 37.884 | d20 | air |  |
| 21 | 14.513 | 2.1 | 1.6968 / 55.5 | element 11 |
| 22 | -14.53 | 0.55 | 1.84666 / 23.9 | element 12 |
| 23 | -42.35 | d23 | air |  |
| 24 | infinity | 2.5 | 1.51633 / 64.1 |  |
| 25 | infinity | 1.22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | -0.294904 | -6.73498E-05 | 5.89193E-07 | -1.03967E-08 |
| 13 | -2.99197 | 1.15822E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.1 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.5 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.18 deg, position 1 | 2.68 | mm | 0.0536 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 15.42 | mm | 0.0617 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.42 | mm | 0.0457 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.86 deg, position 2 | 2.68 | mm | 0.0536 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 64 | mm | 0.256 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.81 | mm | 0.032 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.4 deg, position 3 | 2.68 | mm | 0.0536 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.53659): the printed height is that without distortion.
