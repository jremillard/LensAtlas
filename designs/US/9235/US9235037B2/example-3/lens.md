# Zoom lens, 9 elements, 12.24 to 48.804 mm, f/3.57 to 6.41

- lens: US9235037B2/example-3
- source: US9235037B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.24 to 48.804
- f_number: 3.57 to 6.41
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 9 elements and 8 aspheric surfaces. The focal length is 12.24 to 48.804 mm at f/3.57
to 6.41. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 12.24 | 3.57 | not given | 24.2 | 1.346 | 7.849 |
| 2 | 24.441 | 4.67 | not given | 9.114 | 5.556 | 14.969 |
| 3 | 48.804 | 6.411 | not given | 0.4 | 14.391 | 21.905 |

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
| 7 | 13.066 | 2.415 | 1.8208 / 42.71 | element 4, asphere |
| 8 | 156.306 | 1.285 | air | asphere |
| 9 | infinity | 1 | air | stop |
| 10 | 25.322 | 1.055 | 1.8 / 29.84 | element 5 |
| 11 | 7.246 | 3.754 | 1.497 / 81.54 | element 6 |
| 12 | -21.771 | 0.25 | air |  |
| 13 | 66.44 | 1 | 1.497 / 81.54 | element 7 |
| 14 | 48.9 | d14 | air |  |
| 15 | 505.239 | 1 | 1.61881 / 63.85 | element 8, asphere |
| 16 | 13.517 | d16 | air | asphere |
| 17 | -157.716 | 3.653 | 1.72903 / 54.04 | element 9, asphere |
| 18 | -23.343 | 14.203 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -3.9379E-04 | 1.0647E-05 | -1.6978E-07 | 1.45E-09 | -5.15E-12 |
| 4 | 0 | -4.5183E-04 | 1.1467E-05 | -1.9507E-07 | 1.7598E-09 | -6.6344E-12 |
| 7 | 0 | -4.2932E-06 | 4.6954E-07 | -3.4902E-09 | 3.0475E-11 | 0 |
| 8 | 0 | 6.1702E-05 | 6.0143E-07 | -1.0191E-08 | 8.6614E-11 | 0 |
| 15 | 0 | 1.4476E-04 | -8.0102E-06 | 3.2317E-07 | -4.3184E-09 | 0 |
| 16 | 0 | 2.0586E-04 | -7.8912E-06 | 2.3579E-07 | -2.1593E-09 | 0 |
| 17 | 0 | -6.2356E-05 | 8.0243E-07 | -2.9536E-09 | -2.1108E-12 | 0 |
| 18 | 0 | -5.2173E-05 | 5.386E-07 | -2.4108E-10 | -1.0254E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.24 | mm | 0.049 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.203 | mm | 0.0568 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 24.441 | mm | 0.0978 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.202 | mm | 0.0568 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 48.804 | mm | 0.195 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.203 | mm | 0.0568 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
