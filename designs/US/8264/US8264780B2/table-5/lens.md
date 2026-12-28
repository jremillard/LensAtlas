# Zoom lens, 9 elements, 3.74 to 44.84 mm, f/3.1 to 7.4

- lens: US8264780B2/table-5
- source: US8264780B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.74 to 44.84
- f_number: 3.1 to 7.4
- half_field_deg: 42.4 to 3.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "High zoom-ratio zoom lens system". It has 9
elements and 6 aspheric surfaces. The focal length is 3.74 to 44.84 mm at f/3.1 to 7.4, with a half
field of 42.4 to 3.5 degrees. The table gives 3 positions.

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
| 1 | 3.74 | 3.1 | 42.4 | 0.5 | 10.046 | 2 | 2.425 | 0.589723 |
| 2 | 14.21 | 5 | 10.9 | 10.704 | 4.19 | 8.395 | 1.572 | 0.58922 |
| 3 | 44.84 | 7.4 | 3.5 | 17.034 | 0.526 | 15.262 | 2 | 0.582559 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.901 | 0.75 | 1.92286 / 20.9 | element 1 |
| 2 | 12.867 | 0.361 | air |  |
| 3 | 14.232 | 2.728 | 1.59282 / 68.6 | element 2 |
| 4 | -311.365 | d4 | air |  |
| 5 | 430.453 | 0.55 | 1.883 / 40.8 | element 3 |
| 6 | 4.71 | 1.333 | air |  |
| 7 | 270.476 | 0.5 | 1.7725 / 49.6 | element 4 |
| 8 | 7.306 | 0.1 | air |  |
| 9 | 5.818 | 1.087 | 2.00272 / 19.3 | element 5, asphere |
| 10 | 13.828 | d10 | air | asphere |
| 11 | infinity | 0.15 | air | stop |
| 12 | 4.197 | 1.191 | 1.497 / 81.6 | element 6, asphere |
| 13 | -7.468 | 0.1 | air | asphere |
| 14 | 2.985 | 0.96 | 1.48749 / 70.4 | element 7 |
| 15 | 7.07 | 0.587 | 1.90366 / 31.3 | element 8 |
| 16 | 2.391 | d16 | air |  |
| 17 | 18 | 1.33 | 1.54358 / 55.7 | element 9, asphere |
| 18 | -24.256 | d18 | air | asphere |
| 19 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.56 | air |  |
| 21 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.47E-03 | -1.167E-04 | 1.338E-07 | -9.258E-07 |
| 10 | 0 | -1.511E-03 | -5.296E-05 | -1.013E-05 | 0 |
| 12 | -1 | -1.005E-03 | 1.015E-04 | 3.102E-05 | 0 |
| 13 | 0 | 6.637E-04 | 8.106E-05 | 3.4E-05 | 0 |
| 17 | 0 | 1.173E-03 | -9.534E-05 | 7.747E-06 | -4.776E-07 |
| 18 | 0 | 1.473E-03 | -1.931E-04 | 1.751E-05 | -8.394E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.74 | mm | 0.015 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.4 deg, position 1 | 2.8 | mm | 0.056 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 14.21 | mm | 0.0568 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.00711 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.9 deg, position 2 | 2.8 | mm | 0.056 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 44.84 | mm | 0.179 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0224 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.5 deg, position 3 | 2.8 | mm | 0.056 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
