# Zoom lens, 9 elements, 4.619 to 34.581 mm, f/3.24 to 6.1

- lens: US8014079B2/table-24
- source: US8014079B2
- example: Table 24, TABLE-US-00024 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.619 to 34.581
- f_number: 3.24 to 6.1
- half_field_deg: 40.22 to 6.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 9 elements and 6 aspheric surfaces. The focal length is 4.619 to 34.581 mm at f/3.24 to 6.1,
with a half field of 40.22 to 6.21 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.6192 | 3.23511 | 40.2244 | 0.3 | 8.8683 | 3.15 | 4.0014 | 4.1268 | 0.916646 |
| 2 | 12.6485 | 4.16381 | 16.5154 | 7.7109 | 2.0155 | 3.15 | 8.337 | 5.6471 | 0.947604 |
| 3 | 34.5812 | 6.09975 | 6.2061 | 15 | 0.3026 | 1.47 | 16.1836 | 3.7025 | 1.005872 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.4711 | 0.5 | 1.84666 / 23.8 | element 1 |
| 2 | 12.7778 | 2.7831 | 1.58332 / 59.1 | element 2 |
| 3 | -121.2586 | d3 | air | asphere |
| 4 | 1074.6777 | 0.3 | 1.8047 / 41 | element 3 |
| 5 | 4.4839 | 2.2883 | air | asphere |
| 6 | -14.86 | 0.3 | 1.74993 / 45.4 | element 4 |
| 7 | 22.0231 | 0.1011 | air |  |
| 8 | 11.0967 | 1.0173 | 1.99537 / 20.7 | element 5 |
| 9 | -582.9581 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 5.0956 | 2.2922 | 1.51835 / 70.3 | element 6, asphere |
| 12 | -14.4154 | 0.1 | air | asphere |
| 13 | 4.4112 | 0.9951 | 1.61293 / 37 | element 7 |
| 14 | 6.4811 | 0.3355 | 1.99537 / 20.7 | element 8 |
| 15 | 3.4525 | d15 | air |  |
| 16 | 12.0886 | 1.5719 | 1.51835 / 70.3 | element 9, asphere |
| 17 | -86.8668 | d17 | air | asphere |
| 18 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.1115E-06 | 2.84868E-07 | -7.06629E-09 | -1.13294E-11 | 2.98224E-12 | -3.38291E-14 |
| 5 | 0 | -3.87772E-04 | 1.65802E-05 | -8.20777E-07 | -5.66424E-08 | 8.68245E-14 | -9.37322E-14 |
| 11 | 0 | -4.72136E-04 | 1.05944E-04 | -1.77011E-05 | 1.67716E-06 | 2.85858E-11 | -5.33065E-16 |
| 12 | 0 | 1.14793E-03 | 1.03858E-04 | -1.21012E-05 | 1.63381E-06 | 8.68837E-14 | -5.3736E-16 |
| 16 | 0 | 5.38048E-04 | -1.94053E-05 | 7.05384E-07 | -4.7553E-08 | 0 | 0 |
| 17 | 0 | 7.12718E-04 | -2.24898E-05 | -1.43207E-07 | -2.2822E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6192 | mm | 0.0185 | printed | TABLE-US-00024 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.91665 | mm | 0.006 | printed | TABLE-US-00024 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.2244 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00024 or the text next to it |
| f_2 | focal length | position 2 | 12.6485 | mm | 0.0506 | printed | TABLE-US-00024 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.94762 | mm | 0.00632 | printed | TABLE-US-00024 or the text next to it |
| f_3 | focal length | position 3 | 34.5812 | mm | 0.138 | printed | TABLE-US-00024 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.00596 | mm | 0.0173 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
