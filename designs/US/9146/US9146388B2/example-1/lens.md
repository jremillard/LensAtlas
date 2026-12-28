# Zoom lens, 14 elements, 4.8 to 145.9 mm, f/1.8 to 4.8

- lens: US9146388B2/example-1
- source: US9146388B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 145.9
- f_number: 1.8 to 4.8
- half_field_deg: 32 to 1.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device including
the same". It has 14 elements and 3 aspheric surfaces. The focal length is 4.8 to 145.9 mm at f/1.8
to 4.8, with a half field of 32 to 1.18 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d13 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 1.8 | 32 | 0.6 | 38.34 | 1 | 7.02 |
| 2 | 54.39 | 3.6 | 3.16 | 30.81 | 8.13 | 5.8 | 2.22 |
| 3 | 145.9 | 4.8 | 1.18 | 36.14 | 2.8 | 0.8 | 7.22 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.944 | 1.3 | 1.85124 / 24.5 | element 1 |
| 2 | 39.165 | 3.59 | 1.497 / 81.5 | element 2 |
| 3 | 270.91 | 0.15 | air |  |
| 4 | 59.615 | 2.46 | 1.497 / 81.5 | element 3 |
| 5 | 289.229 | 0.15 | air |  |
| 6 | 34.97 | 2.93 | 1.59522 / 67.7 | element 4 |
| 7 | 98.692 | d7 | air |  |
| 8 | 40.531 | 0.55 | 1.883 / 40.8 | element 5 |
| 9 | 6.195 | 3.64 | air |  |
| 10 | -21.145 | 0.5 | 1.7725 / 49.6 | element 6 |
| 11 | 21.763 | 0.2 | air |  |
| 12 | 12.645 | 1.47 | 1.95906 / 17.5 | element 7 |
| 13 | 38.528 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 10.358 | 4.97 | 1.6935 / 53.2 | element 8, asphere |
| 16 | -111.278 | 0.15 | air | asphere |
| 17 | 12.612 | 0.6 | 1.95906 / 17.5 | element 9 |
| 18 | 7.987 | 1.44 | air |  |
| 19 | 10.985 | 3.8 | 1.4971 / 81.6 | element 10 |
| 20 | -20.029 | d20 | air | asphere |
| 21 | 49.485 | 0.55 | 1.883 / 40.8 | element 11 |
| 22 | 5.55 | 1.04 | 1.95906 / 17.5 | element 12 |
| 23 | 7.212 | d23 | air |  |
| 24 | infinity | 9 | 1.90366 / 31.3 |  |
| 25 | infinity | 1.5 | air |  |
| 26 | 11.37 | 0.5 | 1.95906 / 17.5 | element 13 |
| 27 | 7.714 | 3.1 | 1.62299 / 58.2 | element 14 |
| 28 | -16.811 | 2.5 | air |  |
| 29 | infinity | 1.44 | 1.51633 / 64.1 |  |
| 30 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -0.198282 | -2.37056E-05 | 6.56385E-08 | 5.49759E-10 |
| 16 | 0 | 1.55533E-04 | -3.59762E-07 | 0 |
| 20 | -7.8222 | -6.67733E-05 | 1.59117E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.95 | mm | 0.0158 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.0 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 54.39 | mm | 0.218 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.95 | mm | 0.0272 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.16 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 145.9 | mm | 0.584 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.95 | mm | 0.073 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.18 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.84919): the printed height is that without distortion.
