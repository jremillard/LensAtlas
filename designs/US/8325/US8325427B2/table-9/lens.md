# Zoom lens, 7 elements, 3.5 to 11.2 mm, f/1.9 to 3.8

- lens: US8325427B2/table-9
- source: US8325427B2
- example: Table 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.5 to 11.2
- f_number: 1.9 to 3.8
- half_field_deg: 62.8 to 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Zoom lens system". It has 7
elements and 5 aspheric surfaces. The focal length is 3.5 to 11.2 mm at f/1.9 to 3.8, with a half
field of 62.8 to 17.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d16 |
|---|---|---|---|---|---|---|
| 1 | 3.5 | 1.9 | 62.8 | 10.571 | 8.843 | 3.221326 |
| 2 | 6.3 | 2.3 | 31.4 | 2.173 | 5.991 | 6.073797 |
| 3 | 11.2 | 3.8 | 17.4 | 1.012 | 0.999 | 11.066248 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.365 | 1 | 1.834 / 42.6 | element 1 |
| 2 | 7.4 | 4.365 | air | asphere |
| 3 | -28.901 | 0.9 | 1.7725 / 49.6 | element 2 |
| 4 | 11.43 | 0.211 | air |  |
| 5 | 10.552 | 2.545 | 1.80518 / 25.5 | element 3 |
| 6 | 157.222 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 11.659 | 1.737 | 1.65 / 60.7 | element 4, asphere |
| 9 | -45 | 0.1 | air | asphere |
| 10 | 5.83 | 2.796 | 1.54072 / 47.2 | element 5 |
| 11 | -67.695 | 2.356 | 1.84666 / 23.8 | element 6 |
| 12 | 4.774 | 1.393 | air |  |
| 13 | 7.3 | 3 | 1.61845 / 49.5 | element 7, asphere |
| 14 | -34.774 | 1.26 | air | asphere |
| 15 | infinity | 1 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.301 | -3.989E-05 | 4.775E-07 | 4.889E-09 | -1.621E-10 | -1.106E-11 |
| 8 | -0.649 | 1.04E-04 | 2.872E-05 | -1.275E-06 | 5.313E-08 | 3.757E-09 |
| 9 | 2.519 | 2.075E-04 | 1.712E-05 | 9.875E-07 | -1.187E-07 | 1.011E-08 |
| 13 | 0.231 | -3.215E-04 | -4.854E-05 | 2.656E-06 | -2.312E-09 | -7.586E-09 |
| 14 | 33.634 | 3.157E-04 | -2.655E-05 | 5.209E-06 | -6.593E-07 | 2.596E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.14 | mm | 0.0206 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 62.8 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 6.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.99 | mm | 0.032 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 31.4 deg, position 2 | 3.4 | mm | 0.068 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 11.2 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.98 | mm | 0.0519 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.4 deg, position 3 | 3.4 | mm | 0.068 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
