# Zoom lens, 11 elements, 3.6 to 63 mm, f/3.1 to 5.5

- lens: US8243371B2/table-9
- source: US8243371B2
- example: Table 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.6 to 63
- f_number: 3.1 to 5.5
- half_field_deg: 43.8 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "High zoom-ratio zoom lens system". It has 11
elements and 7 aspheric surfaces. The focal length is 3.6 to 63 mm at f/3.1 to 5.5, with a half
field of 43.8 to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.6 | 3.1 | 43.8 | 0.42 | 12.591 | 2.5 | 2.737 | 0.508233 |
| 2 | 14.1 | 4.9 | 12.1 | 11.159 | 5.495 | 8.114 | 5.126 | 0.506985 |
| 3 | 63 | 5.5 | 2.8 | 22.091 | 1.1 | 11.84 | 1.8 | 0.5016 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.51 | 0.78 | 2.001 / 29.1 | element 1 |
| 2 | 19.466 | 0.577 | air |  |
| 3 | 23.9 | 2.011 | 1.4586 / 90.2 | element 2 |
| 4 | 150.091 | 0.1 | air |  |
| 5 | 18.919 | 2.438 | 1.59282 / 68.6 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | 115.785 | 0.55 | 1.883 / 40.8 | element 4 |
| 8 | 5.647 | 1.735 | air |  |
| 9 | -26.002 | 0.55 | 1.7725 / 49.6 | element 5 |
| 10 | 6.345 | 0.1 | air |  |
| 11 | 5.481 | 1.2 | 2.00178 / 19.3 | element 6, asphere |
| 12 | 13.526 | d12 | air | asphere |
| 13 | infinity | 0.6 | air | stop |
| 14 | 4.03 | 1.349 | 1.497 / 81.6 | element 7, asphere |
| 15 | -10.247 | 0.1 | air | asphere |
| 16 | 3.316 | 1.23 | 1.48749 / 70.4 | element 8 |
| 17 | 7.176 | 0.5 | 1.90366 / 31.3 | element 9 |
| 18 | 2.378 | d18 | air |  |
| 19 | 30.786 | 1.803 | 1.54358 / 55.7 | element 10, asphere |
| 20 | -6.857 | 0.05 | air | asphere |
| 21 | -10.965 | 0.55 | 1.6355 / 23.9 | element 11, asphere |
| 22 | -24.55 | d22 | air |  |
| 23 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.64 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -1.381E-03 | -1.935E-05 | -2.224E-06 | 0 |
| 12 | 0 | -1.075E-03 | -1.999E-06 | -2.218E-06 | 0 |
| 14 | -1 | -1.774E-04 | 1.765E-04 | -2.021E-05 | 0 |
| 15 | 0 | 5.132E-04 | 1.991E-04 | -2.629E-05 | 0 |
| 19 | 0 | 3.729E-04 | 7.916E-05 | -1.644E-06 | 0 |
| 20 | 0 | 3.812E-03 | -2.279E-04 | 9.876E-06 | -1.867E-07 |
| 21 | 0 | 3.073E-03 | -2.291E-04 | 5.125E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.6 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.51 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.8 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 14.1 | mm | 0.0564 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.51 | mm | 0.00705 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.1 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 63 | mm | 0.252 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.51 | mm | 0.0315 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.8 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
