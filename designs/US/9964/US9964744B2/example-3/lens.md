# Zoom lens, 9 elements, 12.24 to 48.804 mm, f/3.57 to 6.41

- lens: US9964744B2/example-3
- source: US9964744B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.24 to 48.804
- f_number: 3.57 to 6.41
- half_field_deg: 45.7 to 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 9 elements and 8 aspheric surfaces. The focal length is 12.24 to 48.804 mm at f/3.57
to 6.41, with a half field of 45.7 to 12.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 12.24 | 3.57 | 45.7 | 24.2 | 1.346 | 7.849 | 14.206106 |
| 2 | 24.441 | 4.67 | 24.2 | 9.114 | 5.556 | 14.969 | 14.206394 |
| 3 | 48.804 | 6.411 | 12.5 | 0.4 | 14.391 | 21.905 | 14.210708 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.848 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 11.14 | 5.015 | air |  |
| 3 | 1984.401 | 1 | 1.62263 / 58.16 | element 2, asphere |
| 4 | 16.34 | 0.7 | air | asphere |
| 5 | 21.277 | 2.585 | 1.84666 / 23.78 | element 3 |
| 6 | 97.119 | d6 | air |  |
| 7 | infinity | 0 | air |  |
| 8 | 13.066 | 2.415 | 1.8208 / 42.71 | element 4, asphere |
| 9 | 156.306 | 1.285 | air | asphere |
| 10 | infinity | 1 | air | stop |
| 11 | 25.322 | 1.055 | 1.8 / 29.84 | element 5 |
| 12 | 7.246 | 3.754 | 1.497 / 81.54 | element 6 |
| 13 | -21.771 | 0.25 | air |  |
| 14 | 66.44 | 1 | 1.497 / 81.54 | element 7 |
| 15 | 48.9 | d15 | air |  |
| 16 | 505.239 | 1 | 1.61881 / 63.85 | element 8, asphere |
| 17 | 13.517 | d17 | air | asphere |
| 18 | -157.716 | 3.653 | 1.72903 / 54.04 | element 9, asphere |
| 19 | -23.343 | d19 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -3.9379E-04 | 1.0647E-05 | -1.6978E-07 | 1.45E-09 | -5.15E-12 |
| 4 | 0 | -4.5183E-04 | 1.1467E-05 | -1.9507E-07 | 1.7598E-09 | -6.6344E-12 |
| 8 | 0 | -4.2932E-06 | 4.6954E-07 | -3.4902E-09 | 3.0475E-11 | 0 |
| 9 | 0 | 6.1702E-05 | 6.0143E-07 | -1.0191E-08 | 8.6614E-11 | 0 |
| 16 | 0 | 1.4476E-04 | -8.0102E-06 | 3.2317E-07 | -4.3184E-09 | 0 |
| 17 | 0 | 2.0586E-04 | -7.8912E-06 | 2.3579E-07 | -2.1593E-09 | 0 |
| 18 | 0 | -6.2356E-05 | 8.0243E-07 | -2.9536E-09 | -2.1108E-12 | 0 |
| 19 | 0 | -5.2173E-05 | 5.386E-07 | -2.4108E-10 | -1.0254E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.24 | mm | 0.049 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.203 | mm | 0.0568 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.7 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 24.441 | mm | 0.0978 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.203 | mm | 0.0568 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 48.804 | mm | 0.195 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.203 | mm | 0.0568 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
