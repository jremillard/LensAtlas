# Zoom lens, 11 elements, 10.3 to 29.1 mm, f/3.51 to 5.77

- lens: US8934176B2/example-9
- source: US8934176B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 29.1
- f_number: 3.51 to 5.77
- half_field_deg: 39.02 to 15.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing optical system". It has 11 elements and 4 aspheric surfaces. The focal length is 10.3
to 29.1 mm at f/3.51 to 5.77, with a half field of 39.02 to 15.28 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d8 | d20 |
|---|---|---|---|---|---|
| 1 | 10.3 | 3.51 | 39.025 | 21.1546 | 20.738849 |
| 2 | 17.3 | 4.14 | 24.82 | 8.815 | 29.338518 |
| 3 | 29.1 | 5.77 | 15.275 | 1.4524 | 43.847066 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.2784 | 1.3 | 1.85135 / 40.1 | element 1 |
| 2 | 8.9447 | 5.3 | air | asphere |
| 3 | -301.3986 | 1 | 1.883 / 40.76 | element 2 |
| 4 | 12.6615 | 1.06 | air |  |
| 5 | 18.9306 | 1.56 | 1.76346 / 26.38 | element 3 |
| 6 | 27.0707 | 1.36 | air |  |
| 7 | 18.2904 | 2.18 | 1.86074 / 23.06 | element 4 |
| 8 | 58.5517 | d8 | air |  |
| 9 | 16.7318 | 1.39 | 1.85135 / 40.1 | element 5, asphere |
| 10 | 11.1081 | 1.81 | 1.5809 / 57.73 | element 6 |
| 11 | 676.4968 | 4.01 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 134.3575 | 1.83 | 1.75197 / 47.49 | element 7 |
| 14 | -10.035 | 1 | 1.83781 / 31.56 | element 8 |
| 15 | -34.0385 | 1.8 | air |  |
| 16 | 13.9946 | 1.35 | 1.77377 / 47.17 | element 9, asphere |
| 17 | 24.7571 | 2.13 | air |  |
| 18 | -54.0166 | 0.8 | 1.8937 / 35.17 | element 10 |
| 19 | 9.5527 | 1.8 | 1.73077 / 40.5 | element 11 |
| 20 | -53.9739 | d20 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.8399 | 9.134E-05 | 4.5205E-07 | 5.5818E-09 | -2.4977E-11 |
| 9 | -4.5386 | 1.0402E-04 | -8.0989E-07 | 1.5095E-08 | -1.1446E-10 |
| 16 | -1.0568 | 1.5624E-04 | 1.5318E-06 | 1.2547E-08 | 0 |
| 20 | 0 | 1.9868E-04 | 1.8409E-06 | 9.4693E-08 | -1.4396E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 20.7334 | mm | 0.0829 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.025 deg, position 1 | 7.96 | mm | 0.159 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 17.3 | mm | 0.0692 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 9.3225 | mm | 0.0373 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.8013 | mm | 0.175 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_2` (calculated 29.3385): printed middle-position Bf 9.3225 is a misprint of
  29.3225 (close-focus block prints 29.32251 and TL=70.81 agrees).
