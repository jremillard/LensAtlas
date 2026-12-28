# Zoom lens, 12 elements, 5.18 to 81.78 mm, f/1.65 to 3.3

- lens: US7940473B2/example-3
- source: US7940473B2
- example: Numerical Example 3, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.18 to 81.78
- f_number: 1.65 to 3.3
- half_field_deg: 30.1 to 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 2 aspheric surfaces. The focal length is 5.18 to 81.78
mm at f/1.65 to 3.3, with a half field of 30.1 to 2.1 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d23 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.18 | 1.65 | 30.1 | 0.6 | 27.22139 | 6.21235 | 8.56027 | 0.671757 |
| 2 | 26.4 | 2.87 | 6.37 | 19.73 | 8.091 | 2.15 | 12.623 | 0.673177 |
| 3 | 81.78 | 3.3 | 2.1 | 26.451 | 1.37 | 10.502 | 4.271 | 0.673221 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.395 | 1.6 | 1.84666 / 23.8 | element 1 |
| 2 | 30.48 | 6.051 | 1.60311 / 60.6 | element 2 |
| 3 | -207.268 | 0.2 | air |  |
| 4 | 25.255 | 3.306 | 1.713 / 53.9 | element 3 |
| 5 | 58.693 | d5 | air |  |
| 6 | 62.427 | 0.75 | 1.883 / 40.8 | element 4 |
| 7 | 7.066 | 2.034 | air |  |
| 8 | 23.199 | 0.7 | 1.883 / 40.8 | element 5 |
| 9 | 14.959 | 1.789 | air |  |
| 10 | -20.195 | 0.65 | 1.713 / 53.9 | element 6 |
| 11 | 50.432 | 0.091 | air |  |
| 12 | 16.95 | 1.666 | 1.92286 / 18.9 | element 7 |
| 13 | 1486.433 | d13 | air |  |
| 14 | infinity | 1.95 | air | stop |
| 15 | 10.531 | 3.036 | 1.6935 / 53.2 | element 8, asphere |
| 16 | 45.79 | 3.186 | air |  |
| 17 | 177.963 | 0.6 | 1.84666 / 23.8 | element 9 |
| 18 | 15.765 | 0.595 | air |  |
| 19 | 19.774 | 2.5 | 1.58313 / 59.4 | element 10, asphere |
| 20 | -135.888 | d20 | air |  |
| 21 | 17.521 | 2.878 | 1.65844 / 50.9 | element 11 |
| 22 | -12.281 | 0.6 | 1.84666 / 23.8 | element 12 |
| 23 | -30.482 | d23 | air |  |
| 24 | infinity | 0.31 | 1.544 / 60 |  |
| 25 | infinity | 1 | 1.514 / 70 |  |
| 26 | infinity | 0.26 | 1.544 / 60 |  |
| 27 | infinity | 0.31 | 1.544 / 60 |  |
| 28 | infinity | 1.154 | air |  |
| 29 | infinity | 0.5 | 1.49 / 70 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.946 | 9.11E-05 | 2.83E-07 | 8E-09 | 1.6E-11 |
| 19 | -0.459 | -2.18E-04 | -7.46E-07 | -5.05E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.18 | mm | 0.0207 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.96 | mm | 0.0478 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 30.1 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 26.4 | mm | 0.106 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 16.02 | mm | 0.0641 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.37 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 81.78 | mm | 0.327 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.67 | mm | 0.0409 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.1 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.86555): the printed height is that without distortion.
