# Zoom lens, 12 elements, 3.1 to 30.23 mm, f/1.85 to 4.48

- lens: US9628714B2/embodiment-7
- source: US9628714B2
- example: Numerical Embodiment 7, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.1 to 30.23
- f_number: 1.85 to 4.48
- half_field_deg: 30.14 to 3.41
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and image pickup apparatus
including the same". It has 12 elements and 3 aspheric surfaces. The focal length is 3.1 to 30.23 mm
at f/1.85 to 4.48, with a half field of 30.14 to 3.41 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 3.1 | 1.85 | 30.14 | 0.36 | 11.15 | 4.29 | 3.41 |
| 2 | 12.92 | 2.68 | 7.93 | 7.93 | 3.59 | 2.13 | 5.58 |
| 3 | 30.23 | 4.48 | 3.41 | 10.58 | 0.93 | 4.47 | 3.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.682 | 0.84 | 1.84666 / 23.9 | element 1 |
| 2 | 13.496 | 3.59 | 1.6968 / 55.5 | element 2 |
| 3 | -150.301 | 0.12 | air |  |
| 4 | 12.108 | 1.84 | 1.83481 / 42.7 | element 3 |
| 5 | 29.322 | d5 | air |  |
| 6 | 29.491 | 0.42 | 1.883 / 40.8 | element 4 |
| 7 | 3.528 | 1.24 | air |  |
| 8 | 20.11 | 0.39 | 1.83481 / 42.7 | element 5 |
| 9 | 7.7 | 0.93 | air |  |
| 10 | -11.509 | 0.39 | 1.7725 / 49.6 | element 6 |
| 11 | 30.542 | 0.26 | air |  |
| 12 | 9.908 | 0.89 | 1.92286 / 18.9 | element 7 |
| 13 | -99.647 | d13 | air |  |
| 14 | infinity | 0.99 | air | stop |
| 15 | 5.592 | 2.1 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -11.955 | 0.3 | air | asphere |
| 17 | 7.431 | 1.23 | 1.48749 / 70.2 | element 9 |
| 18 | -42.954 | 0.36 | 1.8061 / 33.3 | element 10 |
| 19 | 4.822 | d19 | air |  |
| 20 | 8.665 | 2.16 | 1.58313 / 59.4 | element 11, asphere |
| 21 | -4.652 | 0.36 | 1.84666 / 23.9 | element 12 |
| 22 | -8.722 | d22 | air |  |
| 23 | infinity | 1.44 | 1.51633 / 64.1 |  |
| 24 | infinity | 1.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 |
|---|---|---|---|---|---|
| 15 | -0.92755 | 0 | 9.79276E-06 | 0 | 7.68687E-07 |
| 16 | -8.77184 | 0 | 2.69465E-05 | 0 | 0 |
| 20 | -1.3733 | 4.29149E-05 | 0 | 2.12666E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.1 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.44 | mm | 0.0218 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 30.14 deg, position 1 | 1.8 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 12.92 | mm | 0.0517 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.6 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.93 deg, position 2 | 1.8 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 30.23 | mm | 0.121 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.26 | mm | 0.021 | printed | TABLE-US-00014 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.41 deg, position 3 | 1.8 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
