# Zoom lens, 16 elements, 4.43 to 429.712 mm, f/2.7 to 8.29

- lens: US10816781B2/table-8
- source: US10816781B2
- example: Table 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 429.712
- f_number: 2.7 to 8.29
- half_field_deg: 43.39 to 0.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 16 elements and 3 aspheric surfaces. The focal length is 4.43
to 429.712 mm at f/2.7 to 8.29, with a half field of 43.39 to 0.54 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d23 | d26 | d29 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 2.7016 | 43.39124 | 0.75 | 60.1475 | 1.33023 | 5.74536 | 10.3295 | 0.40225 |
| 2 | 43.63 | 5.08497 | 5.27441 | 68.26231 | 19.05527 | 16.10976 | 16.66072 | 1 | 0.424888 |
| 3 | 429.712 | 8.28574 | 0.536 | 102.51459 | 3.07934 | 11.63827 | 46.75849 | 0.98126 | 0.459134 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 263.0063 | 2.3 | 1.7859 / 44.17 | element 1 |
| 2 | 82.7549 | 7 | 1.437 / 95.1 | element 2 |
| 3 | -1109.1351 | 0.1 | air |  |
| 4 | 85.5748 | 5.8 | 1.437 / 95.1 | element 3 |
| 5 | 520.438 | 0.1 | air |  |
| 6 | 84.6851 | 5.0982 | 1.4978 / 82.57 | element 4 |
| 7 | 302.4541 | d7 | air |  |
| 8 | 49.5072 | 1 | 1.883 / 40.66 | element 5 |
| 9 | 11.5546 | 5.7 | air |  |
| 10 | -21.8668 | 0.8 | 1.8348 / 42.73 | element 6 |
| 11 | -21914.366 | 0.1 | air |  |
| 12 | 28.1612 | 3.75 | 1.9229 / 20.88 | element 7 |
| 13 | -46.2757 | 1.5083 | air |  |
| 14 | -19.3983 | 0.7 | 1.6968 / 55.46 | element 8 |
| 15 | 259.7592 | d15 | air |  |
| 16 | infinity | 0.1 | air | stop |
| 17 | 11.6667 | 2.7 | 1.5533 / 71.68 | element 9, asphere |
| 18 | 8376.3479 | 2.0436 | air | asphere |
| 19 | 18.0472 | 1 | 1.9037 / 31.31 | element 10 |
| 20 | 11.0864 | 2 | air |  |
| 21 | 17.1967 | 0.5 | 1.7995 / 42.09 | element 11 |
| 22 | 10.6441 | 3 | 1.4978 / 82.57 | element 12 |
| 23 | -28.9001 | d23 | air |  |
| 24 | -105.3136 | 2.4205 | 1.5317 / 48.78 | element 13 |
| 25 | -17.9207 | 0.5 | 1.4978 / 82.57 | element 14 |
| 26 | 22.981 | d26 | air |  |
| 27 | 29.1256 | 2.0436 | 1.5891 / 61.25 | element 15, asphere |
| 28 | -20 | 0.5 | 1.7174 / 29.57 | element 16 |
| 29 | -45.0948 | d29 | air |  |
| 30 | infinity | 0.21 | 1.5168 / 63.88 |  |
| 31 | infinity | 0.85 | air |  |
| 32 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | -0.0086 | -2.7993E-05 | -4.2955E-07 | 1.1909E-08 | 0 |
| 18 | 0 | 5.0164E-05 | -4.076E-07 | 1.8325E-08 | -6.1745E-11 |
| 27 | -4.5175 | 1.1021E-05 | -2.3098E-07 | 1.6357E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 43.63 | mm | 0.175 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 429.712 | mm | 1.72 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4 | mm | 0.215 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
