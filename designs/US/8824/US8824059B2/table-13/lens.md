# Zoom lens, 9 elements, 5.14 to 14.81 mm, f/2.8 to 4.6

- lens: US8824059B2/table-13
- source: US8824059B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.14 to 14.81
- f_number: 2.8 to 4.6
- half_field_deg: 46.1 to 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Zoom lens system and optical
instrument using the same". It has 9 elements and 5 aspheric surfaces. The focal length is 5.14 to
14.81 mm at f/2.8 to 4.6, with a half field of 46.1 to 17.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d9 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.14 | 2.8 | 46.1 | 4.721 | 20.111 | 9.314 | 0.53014 |
| 2 | 10 | 3.7 | 25.6 | 3.491 | 6.094 | 15.153 | 0.530981 |
| 3 | 14.81 | 4.6 | 17.6 | 3.274 | 1.31 | 20.72 | 0.531011 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.098 | 1.637 | 1.83481 / 37.1 | element 1 |
| 2 | 23.574 | 0.2 | 1.52972 / 42.7 | element 2 |
| 3 | 16.883 | 1.2 | air | asphere |
| 4 | 31.286 | 1.335 | 1.804 / 45.8 | element 3 |
| 5 | 8.865 | 3.198 | air |  |
| 6 | 96.932 | 1.1 | 1.6968 / 55.5 | element 4 |
| 7 | 11.568 | d7 | air |  |
| 8 | 16.474 | 2.484 | 1.84666 / 23.8 | element 5 |
| 9 | 48.064 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 7.364 | 4.726 | 1.49856 / 81.3 | element 6, asphere |
| 12 | -37.019 | 0.199 | air | asphere |
| 13 | 16.966 | 1.997 | 1.497 / 81.6 | element 7 |
| 14 | -18.087 | 2.02 | 1.834 / 37.3 | element 8 |
| 15 | 9.341 | 0.614 | air |  |
| 16 | 13.652 | 2.035 | 1.552 / 68.9 | element 9, asphere |
| 17 | -18.848 | d17 | air | asphere |
| 18 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.62 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -7.497E-05 | -2.593E-07 | 8.86E-10 |
| 11 | 0 | -7.322E-05 | -3.192E-06 | 0 |
| 12 | 0 | 4.259E-04 | -1.23E-05 | 2.503E-07 |
| 16 | 0 | 6.298E-04 | -1.952E-05 | 0 |
| 17 | 0 | 7.105E-04 | 4.132E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.1 deg, position 1 | 4.65 | mm | 0.093 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.6 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 14.81 | mm | 0.0592 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.00741 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.6 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
