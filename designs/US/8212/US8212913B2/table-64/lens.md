# Zoom lens, 12 elements, 4.749 to 85.443 mm, f/2.92 to 4.58

- lens: US8212913B2/table-64
- source: US8212913B2
- example: Table 64, TABLE-US-00064 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.749 to 85.443
- f_number: 2.92 to 4.58
- half_field_deg: 38.81 to 2.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 5 aspheric surfaces. The focal length is 4.749 to 85.443 mm at f/2.92 to
4.58, with a half field of 38.81 to 2.35 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7492 | 2.92218 | 38.8061 | 0.4 | 27.7989 | 4.6967 | 6.2669 | 0.883675 |
| 2 | 26.3755 | 3.78528 | 7.5754 | 20.5746 | 6.0791 | 4.7259 | 13.9571 | 0.823421 |
| 3 | 85.4432 | 4.58117 | 2.3477 | 30.2663 | 2 | 20.5759 | 4.2825 | 0.816643 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.679 | 1.15 | 1.84666 / 23.8 | element 1 |
| 2 | 33.8583 | 5.331 | 1.497 / 81.6 | element 2 |
| 3 | -520.7563 | 0.14 | air |  |
| 4 | 29.0692 | 3.4 | 1.72916 / 54.7 | element 3 |
| 5 | 69.9408 | d5 | air |  |
| 6 | 205.6764 | 1.4 | 1.8047 / 41 | element 4, asphere |
| 7 | 7.6055 | 4.02 | air | asphere |
| 8 | -29.0941 | 0.8 | 1.7725 / 49.6 | element 5 |
| 9 | 13.882 | 0.8911 | air |  |
| 10 | 14.6918 | 2.1 | 1.92286 / 20.9 | element 6 |
| 11 | 247.1848 | d11 | air |  |
| 12 | infinity | 1.2 | air | stop |
| 13 | 6.8427 | 2 | 1.497 / 81.6 | element 7 |
| 14 | 161.7114 | 2.6 | air |  |
| 15 | 12.8698 | 1.7 | 1.74993 / 45.4 | element 8, asphere |
| 16 | -12.1779 | 0.45 | 1.8061 / 33.3 | element 9 |
| 17 | 9.0204 | d17 | air |  |
| 18 | 17.7045 | 2.6 | 1.60602 / 57.4 | element 10, asphere |
| 19 | -14.3378 | 0.55 | 1.68893 / 31.2 | element 11 |
| 20 | -57.2116 | d20 | air |  |
| 21 | -10.2777 | 0.95 | 1.53116 / 56 | element 12 |
| 22 | -6.687 | 0.6 | air | asphere |
| 23 | infinity | 0.9 | 1.51633 / 64 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 6.66004E-05 | -1.45229E-07 | -5.14788E-09 | 3.03201E-11 |
| 7 | 0 | 5.51384E-05 | -2.11529E-06 | 2.02129E-07 | -3.15395E-09 |
| 15 | 0 | -5.62097E-04 | 8.70517E-06 | -2.31793E-06 | 7.04998E-08 |
| 18 | 0 | -1.98764E-06 | 1.51815E-06 | 1.20687E-08 | -1.25213E-09 |
| 22 | 0 | 2.17766E-03 | -1.2533E-04 | 5.84247E-06 | -1.08289E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7492 | mm | 0.019 | printed | TABLE-US-00064 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88377 | mm | 0.006 | printed | TABLE-US-00064 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.8061 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00064 or the text next to it |
| f_2 | focal length | position 2 | 26.3755 | mm | 0.106 | printed | TABLE-US-00064 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.82371 | mm | 0.0132 | printed | TABLE-US-00064 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.5754 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00064 or the text next to it |
| f_3 | focal length | position 3 | 85.4432 | mm | 0.342 | printed | TABLE-US-00064 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.81765 | mm | 0.0427 | printed | TABLE-US-00064 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.3477 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00064 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
