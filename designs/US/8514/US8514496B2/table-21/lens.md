# Zoom lens, 14 elements, 18.6 to 131.83 mm, f/3.6 to 5.81

- lens: US8514496B2/table-21
- source: US8514496B2
- example: Table 21, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.6 to 131.83
- f_number: 3.6 to 5.81
- half_field_deg: 38.35 to 6.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "High zoom-ratio zoom lens
system". It has 14 elements and 2 aspheric surfaces. The focal length is 18.6 to 131.83 mm at f/3.6
to 5.81, with a half field of 38.35 to 6.01 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 18.6 | 3.6 | 38.35 | 2.5 | 19.392 | 7.397 | 36.820009 |
| 2 | 70.08 | 5.2 | 11.16 | 32.793 | 6.64 | 2.442 | 60.703874 |
| 3 | 131.83 | 5.81 | 6.01 | 44.107 | 1.946 | 1.9 | 69.641398 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.583 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 61.443 | 7.709 | 1.5168 / 64.2 | element 2 |
| 3 | -439.811 | 0.15 | air |  |
| 4 | 50.391 | 5.008 | 1.7725 / 49.6 | element 3 |
| 5 | 149.603 | d5 | air |  |
| 6 | 5919.346 | 0.2 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 187.094 | 1.25 | 1.83481 / 42.7 | element 5 |
| 8 | 12.54 | 5.27 | air |  |
| 9 | -39.288 | 1.22 | 1.83481 / 42.7 | element 6 |
| 10 | 49.013 | 0.5 | air |  |
| 11 | 29.258 | 3.68 | 1.84666 / 23.8 | element 7 |
| 12 | -29.258 | 0.685 | air |  |
| 13 | -19.62 | 1.25 | 1.7725 / 49.6 | element 8 |
| 14 | -111.613 | d14 | air |  |
| 15 | infinity | 0.7 | air | stop |
| 16 | 57.787 | 2.282 | 1.48749 / 70.4 | element 9 |
| 17 | -57.787 | 0.5 | air |  |
| 18 | 22.604 | 3.437 | 1.48749 / 70.4 | element 10 |
| 19 | -186.802 | 0.657 | air |  |
| 20 | -40.215 | 1.3 | 1.70154 / 41.2 | element 11 |
| 21 | 267.58 | d21 | air |  |
| 22 | 20.484 | 5.317 | 1.497 / 81.6 | element 12 |
| 23 | -43.744 | 1.916 | air |  |
| 24 | -168.751 | 1.5 | 1.8044 / 39.6 | element 13 |
| 25 | 14.905 | 4.514 | 1.58913 / 61.2 | element 14 |
| 26 | -144.92 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.278E-05 | -8.984E-08 | 2.257E-10 | -1.012E-13 |
| 26 | 0 | 5.045E-05 | 1.998E-07 | 5.18E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | TABLE-US-00021 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.82 | mm | 0.147 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.35 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 70.08 | mm | 0.28 | printed | TABLE-US-00021 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 60.709 | mm | 0.243 | printed | TABLE-US-00021 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.16 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 131.83 | mm | 0.527 | printed | TABLE-US-00021 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.652 | mm | 0.279 | printed | TABLE-US-00021 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.01 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
