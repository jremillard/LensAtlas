# Zoom lens, 12 elements, 5.74 to 33.8 mm, f/1.65 to 4.12

- lens: US10330901B2/embodiment-1
- source: US10330901B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.74 to 33.8
- f_number: 1.65 to 4.12
- half_field_deg: 58.8 to 9.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus having the
zoom lens and image pickup system having the zoom lens". It has 12 elements and 4 aspheric surfaces.
The focal length is 5.74 to 33.8 mm at f/1.65 to 4.12, with a half field of 58.8 to 9.16 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 5.74 | 1.65 | 58.8 | 40.65 | 2.84 | 1.92 | 9.03 |
| 2 | 11.63 | 2.56 | 27.1 | 25.54 | 7.42 | 17.81 | 3.67 |
| 3 | 33.8 | 4.12 | 9.16 | 2.88 | 37.87 | 9.99 | 3.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.434 | 1.2 | 1.883 / 40.8 | element 1 |
| 2 | 13.542 | 9.27 | air |  |
| 3 | -44.698 | 1 | 1.60311 / 60.6 | element 2 |
| 4 | 42.109 | 0.12 | air |  |
| 5 | 30.338 | 2 | 1.99692 / 16.4 | element 3 |
| 6 | 66.274 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 19.744 | 3.9 | 1.88202 / 37.2 | element 4, asphere |
| 9 | -75.673 | 1 | air | asphere |
| 10 | 28.119 | 2.01 | 1.497 / 81.5 | element 5 |
| 11 | -87.275 | 0.5 | 1.84666 / 23.9 | element 6 |
| 12 | 16.22 | 3.11 | air |  |
| 13 | 70.265 | 2.57 | 1.497 / 81.5 | element 7 |
| 14 | -19.671 | d14 | air |  |
| 15 | -18.207 | 0.5 | 1.58313 / 59.4 | element 8, asphere |
| 16 | 99.092 | 2.11 | air | asphere |
| 17 | -11.602 | 2.09 | 1.804 / 46.6 | element 9 |
| 18 | -10.168 | d18 | air |  |
| 19 | 20.457 | 3.26 | 1.6968 / 55.5 | element 10 |
| 20 | -85.827 | 0.11 | air |  |
| 21 | 79.112 | 2.44 | 1.7725 / 49.6 | element 11 |
| 22 | -32.714 | 0.55 | 1.85478 / 24.8 | element 12 |
| 23 | 57.786 | d23 | air |  |
| 24 | infinity | 1.75 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.971302 | 6.17761E-06 | -1.42168E-08 | 6.3821E-10 | 1.67515E-12 |
| 9 | 0 | 2.36818E-05 | -5.38427E-08 | 9.11041E-10 | 0 |
| 15 | 0 | -2.02138E-04 | 2.98417E-06 | -5.11932E-08 | 0 |
| 16 | 194.576 | -1.42104E-04 | 3.03111E-06 | -5.45697E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.74 | mm | 0.023 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.58 | mm | 0.0423 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 58.8 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.63 | mm | 0.0465 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.23 | mm | 0.0209 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 27.1 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 33.8 | mm | 0.135 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.25 | mm | 0.021 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.16 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
