# Zoom lens, 8 elements, 5.145 to 24.258 mm, f/3.4 to 6.21

- lens: US8325424B2/table-39
- source: US8325424B2
- example: Table 39, TABLE-US-00039 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.145 to 24.258
- f_number: 3.4 to 6.21
- half_field_deg: 39.65 to 9.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 5 aspheric surfaces. The focal length is 5.145 to 24.258 mm at f/3.4 to 6.21,
with a half field of 39.65 to 9.01 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1453 | 3.39777 | 39.6513 | 0.5 | 14.541 | 1.8762 | 5.7217 | 0.506958 |
| 2 | 11.1795 | 4.28927 | 18.5719 | 6.6971 | 5.6054 | 5.9504 | 5.8647 | 0.482431 |
| 3 | 24.2583 | 6.21311 | 9.0119 | 12.277 | 1.45 | 15.455 | 2.4832 | 0.495241 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.05992 | 0.7 | 2.14422 / 17.5 | element 1 |
| 2 | 46.46025 | 2.5 | 1.883 / 40.8 | element 2 |
| 3 | -47.7771 | d3 | air | asphere |
| 4 | -22.51907 | 0.9 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.49697 | 0.9678 | air | asphere |
| 6 | 7.89898 | 1.7 | 2.0017 / 20.6 | element 4 |
| 7 | 21.79417 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.55112 | 2.5 | 1.85976 / 40.6 | element 5, asphere |
| 10 | 21.65382 | 0.4 | 2.0017 / 20.6 | element 6 |
| 11 | 4.17957 | 0.6 | air |  |
| 12 | 22.76037 | 1.5 | 1.883 / 40.8 | element 7 |
| 13 | -13.1901 | d13 | air |  |
| 14 | -136.7389 | 1.8 | 1.8042 / 46.5 | element 8, asphere |
| 15 | -15.86951 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.36523E-05 | 9.09025E-08 | -2.14561E-09 | 1.60945E-11 |
| 4 | 0 | 2.88191E-04 | -4.57427E-06 | 4.34209E-08 | -2.20674E-10 |
| 5 | -3.39371 | 2.17647E-03 | -4.18815E-05 | 9.46075E-07 | -1.34979E-08 |
| 9 | -0.288099 | -2.3838E-04 | -5.03439E-06 | 6.9251E-07 | 2.49143E-07 |
| 14 | 0 | -3.29945E-05 | 1.29659E-05 | -6.41813E-07 | 1.26725E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1453 | mm | 0.0206 | printed | TABLE-US-00039 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.50696 | mm | 0.006 | printed | TABLE-US-00039 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.6513 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00039 or the text next to it |
| f_2 | focal length | position 2 | 11.1795 | mm | 0.0447 | printed | TABLE-US-00039 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.48248 | mm | 0.006 | printed | TABLE-US-00039 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.5719 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00039 or the text next to it |
| f_3 | focal length | position 3 | 24.2583 | mm | 0.097 | printed | TABLE-US-00039 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.49531 | mm | 0.0121 | printed | TABLE-US-00039 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.0119 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00039 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
