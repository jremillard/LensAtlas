# Zoom lens, 8 elements, 5.118 to 23.599 mm, f/2.91 to 6.13

- lens: US8004772B2/table-17
- source: US8004772B2
- example: Table 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.118 to 23.599
- f_number: 2.91 to 6.13
- half_field_deg: 39.2 to 9.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 5 aspheric surfaces. The focal length is 5.118 to 23.599 mm at f/2.91 to 6.13,
with a half field of 39.2 to 9.08 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1178 | 2.90501 | 39.2002 | 14.1 | 2.4138 | 4.1974 | 0.410453 |
| 2 | 11.0963 | 4.68134 | 18.9429 | 4.7084 | 9.8111 | 3.3942 | 0.370928 |
| 3 | 23.5995 | 6.13237 | 9.0829 | 0.2 | 22.8264 | 2.5393 | 0.371991 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.426 | 1.06 | 1.86 / 40.6 | element 1 |
| 2 | 5.727 | 1.537 | air | asphere |
| 3 | 8.958 | 1.776 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 17.36 | d4 | air |  |
| 5 | 5.194 | 1.561 | 1.80434 / 40.8 | element 3, asphere |
| 6 | 377.109 | 0.3 | air |  |
| 7 | 17.421 | 1.066 | 1.72916 / 54.7 | element 4 |
| 8 | -13.83 | 0.01 | 1.56732 / 42.8 | element 5 |
| 9 | -13.83 | 0.4 | 1.76182 / 26.6 | element 6 |
| 10 | 4 | 0.583 | air |  |
| 11 | 19.733 | 1.077 | 1.6968 / 55.5 | element 7 |
| 12 | -23.727 | 0.4 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -1047.513 | 1.407 | 1.74993 / 45.4 | element 8, asphere |
| 15 | -14.887 | d15 | air | asphere |
| 16 | infinity | 0.28 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.57344 | 7.4634E-04 | 1.88232E-06 | -3.37126E-06 | 2.89498E-07 | -9.69126E-09 | 1.14218E-10 |
| 3 | 0 | 6.08925E-05 | 2.83846E-06 | -2.14698E-06 | 1.72132E-07 | -5.49899E-09 | 6.19799E-11 |
| 5 | 0 | -5.98636E-04 | -2.84764E-06 | -8.39427E-06 | 2.21918E-06 | -2.87429E-07 | 1.45836E-08 |
| 14 | 0 | -1.30794E-04 | -9.53762E-06 | -1.31083E-06 | 1.80961E-07 | -4.51916E-09 | 0 |
| 15 | 0 | 1.09118E-04 | -3.68938E-05 | 2.09767E-06 | -3.35203E-08 | 5.6869E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1178 | mm | 0.0205 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.41039 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.2002 deg, position 1 | 3.8 | mm | 0.076 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 11.0963 | mm | 0.0444 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.37079 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 23.5995 | mm | 0.0944 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.37158 | mm | 0.0118 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
