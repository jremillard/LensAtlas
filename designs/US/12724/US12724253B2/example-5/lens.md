# Zoom lens, 10 elements, 3.69 to 14.02 mm, f/1.96 to 4.73

- lens: US12724253B2/example-5
- source: US12724253B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.69 to 14.02
- f_number: 1.96 to 4.73
- half_field_deg: 55.88 to 13.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus, and image
pickup system". It has 10 elements and 2 aspheric surfaces. The focal length is 3.69 to 14.02 mm at
f/1.96 to 4.73, with a half field of 55.88 to 13.07 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 3.69 | 1.96 | 55.88 | 18.55 | 3.71 | 0.95 |
| 2 | 7.24 | 3.95 | 25.74 | 10.5 | 1.05 | 11.66 |
| 3 | 14.02 | 4.73 | 13.07 | 2.44 | 10.63 | 10.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.799 | 0.71 | 1.83481 / 42.7 | element 1 |
| 2 | 9.795 | 6.07 | air |  |
| 3 | -14.573 | 0.6 | 1.7725 / 49.6 | element 2 |
| 4 | 13.14 | 0.72 | air |  |
| 5 | 15.29 | 1.94 | 1.95906 / 17.5 | element 3 |
| 6 | 104.715 | d6 | air |  |
| 7 | infinity | 0.14 | air | stop |
| 8 | 9.539 | 4.38 | 1.58313 / 59.4 | element 4, asphere |
| 9 | -45.724 | 1.07 | air | asphere |
| 10 | 23.764 | 1.48 | 1.6968 / 55.5 | element 5 |
| 11 | -30.067 | 0.6 | 1.7552 / 27.5 | element 6 |
| 12 | 8.475 | 1.67 | air |  |
| 13 | 13.371 | 2.39 | 1.552 / 70.7 | element 7 |
| 14 | -11.277 | d14 | air |  |
| 15 | -33.738 | 0.83 | 1.95906 / 17.5 | element 8 |
| 16 | -14.786 | 1.5 | air |  |
| 17 | -12.441 | 0.6 | 2.0509 / 26.9 | element 9 |
| 18 | -115.47 | d18 | air |  |
| 19 | 15.567 | 1.2 | 1.552 / 70.7 | element 10 |
| 20 | 184.405 | 2.6 | air |  |
| 21 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 8 | -1.97205 | 1.86383E-04 |
| 9 | -0.869262 | 3.02826E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.69 | mm | 0.0148 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.12 | mm | 0.0165 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 55.88 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 7.24 | mm | 0.029 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.12 | mm | 0.0165 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 14.02 | mm | 0.0561 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.12 | mm | 0.0165 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
