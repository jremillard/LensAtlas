# Zoom lens, 16 elements, 18.5 to 137.1 mm, f/3.44 to 5.88

- lens: US10670848B2/table-10
- source: US10670848B2
- example: Table 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 137.1
- f_number: 3.44 to 5.88
- half_field_deg: 39.06 to 5.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical device and
method for manufacturing variable power optical system". It has 16 elements and 3 aspheric surfaces.
The focal length is 18.5 to 137.1 mm at f/3.44 to 5.88, with a half field of 39.06 to 5.72 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d15 | d18 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.44 | 39.06 | 1.5 | 22.266 | 7.448 | 3.085 | 10.812 | 38.000515 |
| 2 | 69.6 | 5.33 | 11.17 | 26.954 | 6.835 | 3.683 | 6.849 | 5.669 | 74.244127 |
| 3 | 137.1 | 5.88 | 5.72 | 41.73 | 3 | 2 | 8.533 | 5 | 80.266846 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 162.9959 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 64.5555 | 8.419 | 1.59319 / 67.9 | element 2 |
| 3 | -306.7473 | 0.1 | air |  |
| 4 | 62.8075 | 5.118 | 1.816 / 46.62 | element 3 |
| 5 | 218.0207 | d5 | air |  |
| 6 | 189.4081 | 0.15 | 1.55389 / 38.23 | element 4, asphere |
| 7 | 165.1712 | 1.2 | 1.816 / 46.59 | element 5 |
| 8 | 13.5444 | 5.538 | air |  |
| 9 | -34.1114 | 1 | 1.816 / 46.62 | element 6 |
| 10 | 58.5413 | 0.562 | air |  |
| 11 | 31.5714 | 5.179 | 1.84666 / 23.78 | element 7 |
| 12 | -27.5725 | 0.342 | air |  |
| 13 | -24.7465 | 1 | 1.883 / 40.76 | element 8 |
| 14 | -1085.5444 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 27.7563 | 5.587 | 1.56973 / 66.58 | element 9, asphere |
| 17 | -20.8159 | 1 | 1.85026 / 32.35 | element 10 |
| 18 | -46.2372 | d18 | air |  |
| 19 | 91.8595 | 4.279 | 1.49782 / 82.51 | element 11 |
| 20 | -30.3088 | 2.646 | air |  |
| 21 | -84.0769 | 1.4 | 1.82199 / 43.16 | element 12, asphere |
| 22 | 22.4074 | 2.6 | 1.84666 / 23.78 | element 13 |
| 23 | 36.4556 | d23 | air |  |
| 24 | 211.192 | 3.515 | 1.57737 / 66.3 | element 14 |
| 25 | -45.7168 | 0.1 | air |  |
| 26 | 49.0134 | 7.154 | 1.54032 / 53.56 | element 15 |
| 27 | -18.5326 | 1.3 | 1.90265 / 35.7 | element 16 |
| 28 | -67.8485 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 10.2598 | 8.34883E-06 | -3.33818E-08 | 1.28598E-10 | -3.80577E-13 |
| 16 | -0.9286 | -1.41128E-05 | -1.42043E-08 | 4.71168E-13 | 0 |
| 21 | -0.3275 | 6.04257E-06 | 1.76635E-08 | -3.55283E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38 | mm | 0.152 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.06 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 69.6 | mm | 0.278 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 74.24 | mm | 0.297 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.17 deg, position 2 | 14.25 | mm | 0.285 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 137.1 | mm | 0.548 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 80.27 | mm | 0.321 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.72 deg, position 3 | 14.25 | mm | 0.285 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
