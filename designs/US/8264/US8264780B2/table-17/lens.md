# Zoom lens, 9 elements, 3.31 to 31.78 mm, f/3.5 to 6

- lens: US8264780B2/table-17
- source: US8264780B2
- example: Table 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.31 to 31.78
- f_number: 3.5 to 6
- half_field_deg: 45.5 to 5.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "High zoom-ratio zoom lens system". It has 9
elements and 8 aspheric surfaces. The focal length is 3.31 to 31.78 mm at f/3.5 to 6, with a half
field of 45.5 to 5.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.31 | 3.5 | 45.5 | 0.4 | 10.221 | 2.2 | 2.297 | 0.59189 |
| 2 | 14.2 | 5.5 | 11.2 | 11.525 | 2.885 | 6.313 | 4.35 | 0.595421 |
| 3 | 31.78 | 6 | 5.1 | 16.475 | 1.2 | 13.617 | 2.25 | 0.601308 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.818 | 0.75 | 2.00272 / 19.3 | element 1 |
| 2 | 12.504 | 0.42 | air |  |
| 3 | 14.154 | 2.756 | 1.59282 / 68.6 | element 2 |
| 4 | 781.549 | d4 | air |  |
| 5 | 266.177 | 0.6 | 1.883 / 40.8 | element 3, asphere |
| 6 | 3.784 | 1.712 | air | asphere |
| 7 | 43.818 | 0.55 | 1.755 / 52.3 | element 4 |
| 8 | 7.99 | 0.15 | air |  |
| 9 | 5.432 | 1.041 | 2.00178 / 19.3 | element 5, asphere |
| 10 | 11.002 | d10 | air | asphere |
| 11 | infinity | 0.6 | air | stop |
| 12 | 4.125 | 2.079 | 1.497 / 81.6 | element 6, asphere |
| 13 | -6.207 | 0.1 | air | asphere |
| 14 | 4.702 | 1 | 1.48749 / 70.4 | element 7 |
| 15 | 7.332 | 0.7 | 2.00069 / 25.5 | element 8 |
| 16 | 3.089 | d16 | air |  |
| 17 | 18 | 1.1 | 1.54358 / 55.7 | element 9, asphere |
| 18 | -29.899 | d18 | air | asphere |
| 19 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.51 | air |  |
| 21 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 3.913E-04 | -1.116E-05 | 8.551E-08 | 0 |
| 6 | 0 | -1.306E-03 | -4.044E-05 | 4.95E-07 | 0 |
| 9 | 0 | -2.096E-03 | -2.774E-04 | 1.833E-05 | -1.01E-07 |
| 10 | 0 | -1.623E-03 | -1.998E-04 | 1.145E-05 | 0 |
| 12 | -1 | -9.294E-04 | 3.569E-05 | 1.621E-05 | 0 |
| 13 | 0 | 1.68E-03 | 1.407E-05 | 1.713E-05 | 0 |
| 17 | 0 | -1.354E-04 | -8.598E-05 | -1.947E-05 | 8.376E-07 |
| 18 | 0 | -2.629E-04 | -7.381E-05 | -2.114E-05 | 9.619E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.31 | mm | 0.0132 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.5 deg, position 1 | 2.9 | mm | 0.058 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 14.2 | mm | 0.0568 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.0071 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.2 deg, position 2 | 2.9 | mm | 0.058 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 31.78 | mm | 0.127 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0159 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.1 deg, position 3 | 2.9 | mm | 0.058 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
