# Zoom lens, 11 elements, 14.409 to 43.968 mm, f/3.61 to 5.99

- lens: US8004585B2/embodiment-1
- source: US8004585B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.409 to 43.968
- f_number: 3.61 to 5.99
- half_field_deg: 40.31 to 13.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 11 elements and one aspheric surface. The focal length is
14.409 to 43.968 mm at f/3.61 to 5.99, with a half field of 40.31 to 13.69 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4088 | 3.60905 | 40.3126 | 0.5 | 4.425 | 11.5485 | 15.841159 |
| 2 | 25.1686 | 4.84348 | 23.7421 | 6.5616 | 2.524 | 6.6183 | 25.458212 |
| 3 | 43.9679 | 5.99491 | 13.689 | 14.9075 | 2.998 | 3.1 | 36.326223 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.2171 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 25.4347 | 5.1921 | 1.8042 / 46.5 | element 2 |
| 3 | 981.9553 | d3 | air |  |
| 4 | 82.5904 | 0.7 | 1.883 / 40.8 | element 3 |
| 5 | 9.3802 | 4.7579 | air |  |
| 6 | -35.7324 | 0.7 | 1.8042 / 46.5 | element 4 |
| 7 | 44.3284 | 0.15 | air |  |
| 8 | 18.9404 | 3.0402 | 1.84666 / 23.8 | element 5 |
| 9 | -49.2105 | d9 | air |  |
| 10 | -19.76 | 0.8 | 1.8042 / 46.5 | element 6 |
| 11 | -138.2854 | d11 | air |  |
| 12 | 41.9176 | 2.2702 | 1.48749 / 70.4 | element 7 |
| 13 | -18.7875 | 3 | air | asphere |
| 14 | infinity | 0.8 | air | stop |
| 15 | 11.8059 | 9.5987 | 1.48749 / 70.4 | element 8 |
| 16 | -9.2504 | 0.8 | 1.80991 / 41 | element 9 |
| 17 | -19.1709 | 0.1 | air |  |
| 18 | 22.7329 | 0.8 | 1.8433 / 24.7 | element 10 |
| 19 | 9.424 | 8.9308 | air |  |
| 20 | 21.0266 | 2.0303 | 1.7822 / 25.7 | element 11 |
| 21 | 41.2953 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.222931 | 3.37806E-05 | 7.70077E-07 | -4.63479E-08 | 7.39065E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4088 | mm | 0.0576 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.84139 | mm | 0.0634 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.3126 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 25.1686 | mm | 0.101 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.45859 | mm | 0.102 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 43.9679 | mm | 0.176 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 36.32682 | mm | 0.145 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
