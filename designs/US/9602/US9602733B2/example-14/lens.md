# Zoom lens, 10 elements, 12.62 to 36.34 mm, f/2.86 to 5.17

- lens: US9602733B2/example-14
- source: US9602733B2
- example: Example 14, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.62 to 36.34
- f_number: 2.86 to 5.17
- half_field_deg: 46.05 to 16.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 10 elements and 6 aspheric surfaces. The focal length
is 12.62 to 36.34 mm at f/2.86 to 5.17, with a half field of 46.05 to 16.75 degrees. The table gives
3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 12.62 | 2.86 | 46.05 | 19.87 | 1.5 | 2.94 |
| 2 | 21.72 | 3.78 | 27.255 | 7.61 | 4.1 | 8.64 |
| 3 | 36.34 | 5.17 | 16.745 | 0.3 | 8.12 | 15.89 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60 | 0.9 | 1.91082 / 35.25 | element 1 |
| 2 | 12.991 | 5.25 | air |  |
| 3 | -39.482 | 0.8 | 1.59201 / 67.02 | element 2, asphere |
| 4 | 94.022 | 0.52 | air | asphere |
| 5 | 41.845 | 2.5 | 1.92286 / 18.9 | element 3 |
| 6 | -1238.605 | d6 | air |  |
| 7 | 13.943 | 2.77 | 1.58313 / 59.38 | element 4, asphere |
| 8 | -120.649 | 2 | air | asphere |
| 9 | infinity | 1 | air | stop |
| 10 | 15.051 | 2 | 1.66998 / 39.27 | element 5 |
| 11 | 25 | 1 | 1.80518 / 25.42 | element 6 |
| 12 | 10.003 | 1.41 | air |  |
| 13 | 17.25 | 2.5 | 1.8061 / 40.92 | element 7 |
| 14 | -15.568 | 1 | 1.84666 / 23.78 | element 8 |
| 15 | -117.92 | d15 | air |  |
| 16 | 46.691 | 1 | 1.85135 / 40.1 | element 9, asphere |
| 17 | 14.483 | d17 | air | asphere |
| 18 | -38.544 | 3.04 | 1.83481 / 42.71 | element 10 |
| 19 | -20 | 12.34 | air |  |
| 20 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 2.33547E-06 | -1.51329E-07 |
| 4 | 0 | -1.61652E-05 | -1.76376E-07 |
| 7 | 0 | -3.83243E-05 | 0 |
| 8 | 0 | 6.69603E-06 | 1.11614E-07 |
| 16 | 0 | -1.0194E-04 | -6.25158E-07 |
| 17 | 0 | -3.2103E-05 | -1.10392E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.62 | mm | 0.0505 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.05 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.09 | mm | 0.0604 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 21.72 | mm | 0.0869 | printed | TABLE-US-00014 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 27.255 deg, position 2 | 11.15 | mm | 0.223 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.09 | mm | 0.0604 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 36.34 | mm | 0.145 | printed | TABLE-US-00014 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 16.745 deg, position 3 | 11.15 | mm | 0.223 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 15.09 | mm | 0.0604 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, back
  focus.
