# Zoom lens, 12 elements, 3.97 to 38.9 mm, f/1.85 to 2.88

- lens: US8284498B2/example-5
- source: US8284498B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.97 to 38.9
- f_number: 1.85 to 2.88
- half_field_deg: 41.16 to 5.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 3.97 to 38.9 mm at f/1.85
to 2.88, with a half field of 41.16 to 5.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d23 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.97 | 1.85 | 41.16 | 0.68 | 22.99 | 15.41 | 3.54 | 6.77 | 0.001424 |
| 2 | 20.23 | 2.62 | 9.74 | 19.89 | 4.3 | 6 | 7.43 | 11.79 | -0.004962 |
| 3 | 38.9 | 2.88 | 5.1 | 26.64 | 2.18 | 2.24 | 4.67 | 13.66 | 0.009525 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.044 | 1.8 | 1.84666 / 23.9 | element 1 |
| 2 | 32.377 | 7.98 | 1.60311 / 60.6 | element 2 |
| 3 | 384.477 | 0.2 | air |  |
| 4 | 29.483 | 3.37 | 1.6968 / 55.5 | element 3 |
| 5 | 70.172 | d5 | air |  |
| 6 | 53.719 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 8.281 | 4.02 | air |  |
| 8 | 65.026 | 0.85 | 1.8061 / 33.3 | element 5 |
| 9 | 14.683 | 2.24 | air |  |
| 10 | -29.241 | 0.8 | 1.804 / 46.6 | element 6 |
| 11 | 58.25 | 0.12 | air |  |
| 12 | 21.358 | 2.23 | 1.92286 / 18.9 | element 7 |
| 13 | -90.257 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 12.709 | 3.22 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -213.627 | 4.58 | air |  |
| 17 | 111.036 | 0.8 | 1.80518 / 25.4 | element 9 |
| 18 | 14.346 | 0.44 | air |  |
| 19 | 17.01 | 2.46 | 1.58313 / 59.4 | element 10, asphere |
| 20 | -30.355 | d20 | air |  |
| 21 | 21.876 | 2.45 | 1.6968 / 55.5 | element 11 |
| 22 | -23.378 | 0.8 | 1.84666 / 23.9 | element 12 |
| 23 | -187.189 | d23 | air |  |
| 24 | infinity | 0.19 | 1.544 / 60 |  |
| 25 | infinity | 0.26 | 1.544 / 60 |  |
| 26 | infinity | 0.8 | 1.514 / 70 |  |
| 27 | infinity | 0.19 | 1.544 / 60 |  |
| 28 | infinity | 1 | air |  |
| 29 | infinity | 0.5 | 1.49 / 70 |  |
| 30 | infinity | 1 | air |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -1.104 | 1.25699E-05 | 4.59169E-08 | 1.1402E-11 |
| 19 | -1.35359 | -3.00917E-05 | 3.13643E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.97 | mm | 0.0159 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.05 | mm | 0.0402 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.16 deg, position 1 | 3.47 | mm | 0.0694 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 20.23 | mm | 0.0809 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.06 | mm | 0.0602 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.74 deg, position 2 | 3.47 | mm | 0.0694 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 38.9 | mm | 0.156 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 16.94 | mm | 0.0678 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.1 deg, position 3 | 3.47 | mm | 0.0694 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.38632): the printed height is that without distortion.
