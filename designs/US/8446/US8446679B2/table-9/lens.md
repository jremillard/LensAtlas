# Zoom lens, 8 elements, 18.6 to 52.99 mm, f/3.6 to 6.7

- lens: US8446679B2/table-9
- source: US8446679B2
- example: Table 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.6 to 52.99
- f_number: 3.6 to 6.7
- half_field_deg: 43 to 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging apparatus
using the same". It has 8 elements and 4 aspheric surfaces. The focal length is 18.6 to 52.99 mm at
f/3.6 to 6.7, with a half field of 43 to 15.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 18.6 | 3.6 | 43 | 13.529 | 7.464 | 3.617 | 0.999852 |
| 2 | 28 | 4.9 | 28.5 | 8.613 | 4.095 | 14.826 | 1.000383 |
| 3 | 52.99 | 6.7 | 15.2 | 2 | 1 | 40.651 | 1.00736 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 436.154 | 1.2 | 1.618 / 63.4 | element 1 |
| 2 | 12.09 | 3.223 | air |  |
| 3 | 14.679 | 2.275 | 1.84666 / 23.8 | element 2 |
| 4 | 21.358 | d4 | air |  |
| 5 | infinity | 2.55 | air | stop |
| 6 | 15.119 | 5.946 | 1.497 / 81.6 | element 3 |
| 7 | -12.709 | 3.801 | 1.90366 / 31.3 | element 4 |
| 8 | -42.498 | 1.13 | air |  |
| 9 | 58.643 | 3.725 | 1.59201 / 67 | element 5, asphere |
| 10 | -16.736 | d10 | air | asphere |
| 11 | 35.815 | 1.5 | 1.52538 / 56.3 | element 6, asphere |
| 12 | 15.48 | 3.177 | air |  |
| 13 | -37.301 | 2.498 | 1.60641 / 27.2 | element 7 |
| 14 | -20.712 | 2.579 | air | asphere |
| 15 | -10.047 | 1.2 | 1.60311 / 60.7 | element 8 |
| 16 | -26.977 | d16 | air |  |
| 17 | infinity | 2 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -6.45E-05 | 3.34E-07 | 0 |
| 10 | 0 | 3.484E-05 | 3.835E-07 | 0 |
| 11 | 0 | 2.09E-05 | 3.044E-07 | 0 |
| 14 | 0 | -5.136E-05 | -2.85E-07 | -3.297E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.0 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 28.5 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 52.99 | mm | 0.212 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.2 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
