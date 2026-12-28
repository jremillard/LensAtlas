# Zoom lens, 9 elements, 5.09 to 58.8 mm, f/3.2 to 6.08

- lens: US8873169B2/embodiment-5
- source: US8873169B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.09 to 58.8
- f_number: 3.2 to 6.08
- half_field_deg: 37.73 to 3.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus using
the same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.09 to 58.8 mm at f/3.2
to 6.08, with a half field of 37.73 to 3.69 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.09 | 3.2 | 37.73 | 1.27 | 15.42 | 1 | 1 | 6.77 |
| 2 | 17.77 | 4.47 | 12.33 | 12.62 | 3.68 | 3.61 | 1.82 | 10.37 |
| 3 | 58.8 | 6.08 | 3.69 | 24.23 | 0.47 | 5.24 | 13.79 | 3.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.898 | 0.8 | 1.95906 / 17.5 | element 1 |
| 2 | 18.547 | 3.5 | 1.55332 / 71.7 | element 2 |
| 3 | -263.839 | d3 | air | asphere |
| 4 | -23.566 | 0.7 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 4.918 | 2.5 | air | asphere |
| 6 | 10.464 | 1.2 | 1.95906 / 17.5 | element 4 |
| 7 | 22.589 | d7 | air |  |
| 8 | 6.926 | 1.2 | 1.58313 / 59.4 | element 5, asphere |
| 9 | -42.542 | 0.92 | air | asphere |
| 10 | infinity | 1.48 | air | stop |
| 11 | 10.653 | 0.5 | 1.92286 / 18.9 | element 6 |
| 12 | 6.149 | 0.54 | air |  |
| 13 | 2965.009 | 1.2 | 1.60311 / 60.6 | element 7 |
| 14 | -9.215 | d14 | air |  |
| 15 | -65.344 | 0.5 | 1.883 / 40.8 | element 8 |
| 16 | 30.514 | d16 | air |  |
| 17 | 11.25 | 1.9 | 1.55332 / 71.7 | element 9, asphere |
| 18 | 458.109 | d18 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -2317.82 | -7.48176E-06 | 1.43382E-07 | -1.14768E-09 | 4.1883E-12 |
| 4 | -12.7771 | -1.38478E-04 | 1.07097E-05 | -3.77843E-07 | 5.62577E-09 |
| 5 | -0.82349 | -1.31358E-04 | 2.49428E-05 | -1.61602E-06 | 4.55722E-08 |
| 8 | -1.16477 | 8.23813E-05 | 2.64768E-05 | 8.50599E-07 | -1.76514E-07 |
| 9 | -258.023 | -1.68966E-04 | 6.95357E-05 | -3.70661E-06 | 4.34102E-08 |
| 17 | -0.312321 | 1.21432E-05 | 1.76279E-06 | -1.06415E-07 | 2.83861E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.09 | mm | 0.0204 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.2 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.73 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 17.77 | mm | 0.0711 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.8 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 58.8 | mm | 0.235 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.46 | mm | 0.0294 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
