# Zoom lens, 12 elements, 14.563 to 43.436 mm, f/3.64 to 5.83

- lens: US8625202B2/embodiment-2
- source: US8625202B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.563 to 43.436
- f_number: 3.64 to 5.83
- half_field_deg: 39.19 to 14.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, lens barrel, interchangeable
lens apparatus and camera system". It has 12 elements and 5 aspheric surfaces. The focal length is
14.563 to 43.436 mm at f/3.64 to 5.83, with a half field of 39.19 to 14.54 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.5633 | 3.64091 | 39.1923 | 0.4955 | 14.8795 | 10.1503 | 2.6746 | 2.7349 | 14.250982 |
| 2 | 25.2004 | 5.32805 | 24.435 | 6.5745 | 8.8006 | 4.3836 | 7.912 | 3.2642 | 14.253135 |
| 3 | 43.4357 | 5.82603 | 14.5434 | 12.0832 | 3.2922 | 0.5288 | 10.9831 | 4.0478 | 14.254361 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.8727 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 22.7502 | 0.2837 | 1.51345 / 49.9 | element 2 |
| 3 | 25.0745 | 0.2 | air | asphere |
| 4 | 20.2 | 6.4118 | 1.7725 / 49.6 | element 3 |
| 5 | 323.1343 | d5 | air |  |
| 6 | 60.2728 | 0.6 | 2.001 / 29.1 | element 4 |
| 7 | 9.0664 | 3.5008 | air |  |
| 8 | 97.529 | 0.5 | 1.6968 / 55.5 | element 5 |
| 9 | 14.9994 | 0.9567 | air |  |
| 10 | 13.0399 | 1.8556 | 1.94595 / 18 | element 6 |
| 11 | 27.5492 | d11 | air |  |
| 12 | infinity | 0.65 | air | stop |
| 13 | 41.9723 | 1.1812 | 1.60602 / 57.4 | element 7, asphere |
| 14 | -41.0174 | d14 | air |  |
| 15 | 20.7804 | 2.5879 | 1.58913 / 61.3 | element 8 |
| 16 | -32.6261 | 0.2302 | air |  |
| 17 | 15.6781 | 3.0935 | 1.6968 / 55.5 | element 9 |
| 18 | -26.8685 | 0.5 | 1.90366 / 31.3 | element 10 |
| 19 | 11.3869 | d19 | air |  |
| 20 | 557.7549 | 2.0844 | 1.58332 / 59.1 | element 11, asphere |
| 21 | -21.1995 | d21 | air |  |
| 22 | 145.4139 | 1.3538 | 1.5436 / 56 | element 12, asphere |
| 23 | 26.7831 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 5.78173E-06 | 8.32865E-08 | -8.92429E-10 | 6.70059E-12 | -2.44068E-14 | 3.74343E-17 |
| 13 | 0 | -2.43435E-05 | -1.58424E-07 | -1.2534E-08 | 3.20084E-10 | 0 | 0 |
| 20 | 0 | -6.98266E-05 | 1.33045E-06 | -6.62481E-09 | -1.59403E-11 | 0 | 0 |
| 22 | 9.79472 | -4.90072E-04 | -1.0223E-06 | -5.16888E-09 | -3.92412E-10 | 0 | 0 |
| 23 | 0 | -5.75455E-04 | 6.81282E-07 | -3.38259E-09 | -1.17658E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.5633 | mm | 0.0583 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.2509 | mm | 0.057 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.1923 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 25.2004 | mm | 0.101 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.25308 | mm | 0.057 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 43.4357 | mm | 0.174 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.25445 | mm | 0.057 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants.
