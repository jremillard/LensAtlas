# Zoom lens, 11 elements, 10.3 to 29.1 mm, f/3.64 to 5.86

- lens: US8934176B2/example-13
- source: US8934176B2
- example: Example 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 29.1
- f_number: 3.64 to 5.86
- half_field_deg: 39.41 to 15.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing optical system". It has 11 elements and 3 aspheric surfaces. The focal length is 10.3
to 29.1 mm at f/3.64 to 5.86, with a half field of 39.41 to 15.29 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d21 |
|---|---|---|---|---|---|
| 1 | 10.3 | 3.64 | 39.41 | 23.8288 | 18.439041 |
| 2 | 18.75 | 4.57 | 23.135 | 7.904 | 27.800732 |
| 3 | 29.1 | 5.86 | 15.29 | 1 | 39.266267 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.59 | 1.8 | 1.77377 / 47.17 | element 1 |
| 2 | 8.3834 | 5.81 | air | asphere |
| 3 | -330.2204 | 0.8 | 1.755 / 52.32 | element 2 |
| 4 | 20.4287 | 0.9 | air |  |
| 5 | 34.6426 | 1.58 | 1.69895 / 30.13 | element 3 |
| 6 | 56.8065 | 0.2 | air |  |
| 7 | 17.3398 | 2.42 | 1.80518 / 25.42 | element 4 |
| 8 | 40.5926 | d8 | air |  |
| 9 | 38.9358 | 0.8 | 1.84666 / 23.78 | element 5 |
| 10 | 20.3696 | 2.02 | 1.64 / 60.08 | element 6 |
| 11 | -52.1553 | 3.41 | air |  |
| 12 | infinity | 0.4 | air | stop |
| 13 | 8.7558 | 2.14 | 1.603 / 65.44 | element 7 |
| 14 | 11.3294 | 2.22 | air |  |
| 15 | 25.7295 | 1.53 | 1.77377 / 47.17 | element 8 |
| 16 | 836.1941 | 1.7 | air | asphere |
| 17 | -63.5509 | 1.9 | 1.497 / 81.54 | element 9 |
| 18 | -10.3135 | 0.8 | 1.83481 / 42.71 | element 10 |
| 19 | 12.9668 | 0.5 | air |  |
| 20 | 13.3652 | 2.59 | 1.6691 / 55.42 | element 11 |
| 21 | -20.7258 | d21 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.3105 | 2.9268E-06 | 5.0186E-08 | 2.072E-09 | -2.1936E-11 |
| 16 | 10 | 1.1167E-05 | 1.2804E-06 | -9.7386E-08 | 2.7299E-09 |
| 21 | 2.1942 | 1.5565E-04 | 1.5752E-06 | 1.961E-08 | 9.0671E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.4425 | mm | 0.0738 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.41 deg, position 1 | 7.96 | mm | 0.159 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 18.75 | mm | 0.075 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.8042 | mm | 0.111 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.271 | mm | 0.157 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
