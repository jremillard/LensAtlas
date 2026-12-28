# Zoom lens, 6 elements, 28.94 to 115.8 mm, f/5.9 to 13.4

- lens: US7173770B2/data-1
- source: US7173770B2
- example: Numerical Data 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.94 to 115.8
- f_number: 5.9 to 13.4
- half_field_deg: 37.45 to 10.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and imaging apparatus using the same".
It has 6 elements and 2 aspheric surfaces. The focal length is 28.94 to 115.8 mm at f/5.9 to 13.4,
with a half field of 37.45 to 10.55 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d5 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 28.94 | 5.9 | 37.45 | 2.34 | 2.55 | 12.54 | 8.289877 |
| 2 | 58 | 9.1 | 20.4 | 5.86 | 3.66 | 7.08 | 30.174685 |
| 3 | 115.8 | 13.4 | 10.55 | 12.29 | 4.77 | 3.45 | 65.680753 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.081 | 1 | 1.6727 / 32.1 | element 1 |
| 2 | -38.04 | 0.2 | air |  |
| 3 | 23.222 | 2.46 | 1.48749 / 70.23 | element 2 |
| 4 | -34.496 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -10.58 | 1 | 1.72916 / 54.68 | element 3 |
| 7 | -72.938 | 0.23 | air |  |
| 8 | 73.863 | 2.81 | 1.51823 / 58.9 | element 4 |
| 9 | -15.671 | 0.2 | air |  |
| 10 | 116.92 | 3.3 | 1.58313 / 59.46 | element 5 |
| 11 | -13.127 | d11 | air | asphere |
| 12 | -12.183 | 1.5 | 1.6935 / 53.18 | element 6, asphere |
| 13 | 175.199 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 9.5186E-05 | 5.5869E-07 | -6.9259E-09 | 1.2356E-10 |
| 12 | 0 | 1.0076E-04 | 1.7893E-07 | -7.6886E-10 | 2.3066E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.94 | mm | 0.116 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.45 deg, position 1 | 21.63 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 58 | mm | 0.232 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.4 deg, position 2 | 21.63 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 115.8 | mm | 0.463 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.55 deg, position 3 | 21.63 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
