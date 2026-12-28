# Zoom lens, 16 elements, 3.59 to 36.05 mm, f/1.4 to 3

- lens: US8878982B2/example-5
- source: US8878982B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.59 to 36.05
- f_number: 1.4 to 3
- half_field_deg: 35.4 to 3.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the same". It has 16 elements and 2 aspheric surfaces. The focal length is 3.59 to 36.05 mm at
f/1.4 to 3, with a half field of 35.4 to 3.57 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d27 | d30 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.59 | 1.4 | 35.4 | 1.11 | 10 | 17.15 | 6.76 | 1.5 | 3.99859 |
| 2 | 14.03 | 2.58 | 9.15 | 17.49 | 4.58 | 6.19 | 2.88 | 5.37 | 4.007423 |
| 3 | 36.05 | 3 | 3.57 | 23.25 | 2.5 | 2.5 | 3.34 | 4.92 | 4.000415 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -445.578 | 1.4 | 2.00069 / 25.5 | element 1 |
| 2 | 45.403 | 4.63 | 1.6968 / 55.5 | element 2 |
| 3 | -113.613 | 0.15 | air |  |
| 4 | 48.425 | 2.47 | 1.804 / 46.6 | element 3 |
| 5 | 183.964 | 0.15 | air |  |
| 6 | 28.615 | 3.09 | 1.804 / 46.6 | element 4 |
| 7 | 78.172 | d7 | air |  |
| 8 | -299.776 | 0.8 | 1.883 / 40.8 | element 5 |
| 9 | 6.454 | 1.93 | air |  |
| 10 | -40.545 | 0.6 | 1.83481 / 42.7 | element 6 |
| 11 | 30.252 | 1.39 | air |  |
| 12 | -9.815 | 0.6 | 2.001 / 29.1 | element 7 |
| 13 | -30.952 | 0.16 | air |  |
| 14 | 84.51 | 2 | 1.94595 / 18 | element 8 |
| 15 | -15.051 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 32.773 | 3.33 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -24.703 | 0.15 | air |  |
| 19 | -182.27 | 2.4 | 1.48749 / 70.2 | element 10 |
| 20 | -32.549 | 0.3 | air |  |
| 21 | 26.751 | 0.8 | 2.00069 / 25.5 | element 11 |
| 22 | 12.48 | 2.54 | air |  |
| 23 | 21.274 | 5.2 | 1.58313 / 59.4 | element 12 |
| 24 | -12.75 | 1.78 | air | asphere |
| 25 | 32.027 | 1.12 | 1.92286 / 18.9 | element 13 |
| 26 | 109.308 | 0.8 | 1.91082 / 35.3 | element 14 |
| 27 | 11.929 | d27 | air |  |
| 28 | 11.11 | 4.24 | 1.59282 / 68.6 | element 15 |
| 29 | -14.053 | 0.8 | 1.92286 / 18.9 | element 16 |
| 30 | -33.885 | d30 | air |  |
| 31 | infinity | 2 | 1.51633 / 64.1 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 0 | -1.937E-04 | 1.968E-07 | -1.475E-08 |
| 24 | 0 | 8.161E-06 | -2.229E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.59 | mm | 0.0144 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.82 | mm | 0.0273 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.4 deg, position 1 | 2.25 | mm | 0.045 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 14.03 | mm | 0.0561 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.69 | mm | 0.0428 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.15 deg, position 2 | 2.25 | mm | 0.045 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 36.05 | mm | 0.144 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.24 | mm | 0.041 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.57 deg, position 3 | 2.25 | mm | 0.045 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
