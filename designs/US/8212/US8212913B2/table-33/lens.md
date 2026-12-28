# Zoom lens, 11 elements, 4.757 to 82.557 mm, f/2.92 to 5.07

- lens: US8212913B2/table-33
- source: US8212913B2
- example: Table 33, TABLE-US-00033 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.757 to 82.557
- f_number: 2.92 to 5.07
- half_field_deg: 38.54 to 2.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 3 aspheric surfaces. The focal length is 4.757 to 82.557 mm at f/2.92 to
5.07, with a half field of 38.54 to 2.48 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7567 | 2.91683 | 38.5428 | 0.6 | 29.5598 | 5.7531 | 6.257 | 0.879794 |
| 2 | 33.0001 | 3.47905 | 6.2844 | 23.2693 | 3.4821 | 2.9568 | 13.0162 | 0.864279 |
| 3 | 82.5572 | 5.06796 | 2.4795 | 28.7251 | 2.4 | 23.3811 | 3.4581 | 0.859592 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.26228 | 1.15 | 2.2 / 24 | element 1 |
| 2 | 29.58825 | 5.2766 | 1.497 / 81.6 | element 2 |
| 3 | 409.30698 | 0.15 | air |  |
| 4 | 27.49451 | 3.8724 | 1.75375 / 48.2 | element 3 |
| 5 | 73.18604 | d5 | air |  |
| 6 | 29.00749 | 0.7 | 2 / 40 | element 4 |
| 7 | 8.5175 | 4.4 | air |  |
| 8 | -21.83943 | 0.8 | 1.78385 / 43.7 | element 5 |
| 9 | 13.18575 | 1.3967 | air |  |
| 10 | 18.56196 | 1.676 | 1.99537 / 20.7 | element 6 |
| 11 | -290.97026 | d11 | air | asphere |
| 12 | infinity | 1.2 | air | stop |
| 13 | 8.73101 | 1.5491 | 1.70451 / 55 | element 7 |
| 14 | 134.42539 | 1.9166 | air |  |
| 15 | 10.87085 | 1.8983 | 1.73241 / 52.3 | element 8, asphere |
| 16 | -9.41755 | 0.45 | 1.74673 / 33.9 | element 9 |
| 17 | 6.48549 | d17 | air |  |
| 18 | 13.62788 | 2.5 | 1.487 / 70.4 | element 10, asphere |
| 19 | -12.50777 | 0.45 | 1.83294 / 27.9 | element 11 |
| 20 | -20.88993 | d20 | air |  |
| 21 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -1.79995E-05 | 2.21401E-07 | -2.93029E-09 | 2.64752E-11 |
| 15 | 0 | -2.84299E-04 | -1.82002E-06 | -3.20703E-07 | 7.71955E-09 |
| 18 | 0 | -3.8148E-05 | 1.94606E-06 | -2.8914E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7567 | mm | 0.019 | printed | TABLE-US-00033 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.87956 | mm | 0.006 | printed | TABLE-US-00033 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5428 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00033 or the text next to it |
| f_2 | focal length | position 2 | 33.0001 | mm | 0.132 | printed | TABLE-US-00033 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.86395 | mm | 0.0165 | printed | TABLE-US-00033 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.2844 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00033 or the text next to it |
| f_3 | focal length | position 3 | 82.5572 | mm | 0.33 | printed | TABLE-US-00033 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.85904 | mm | 0.0413 | printed | TABLE-US-00033 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.4795 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
