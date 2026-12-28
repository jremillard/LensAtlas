# Zoom lens, 12 elements, 4.752 to 82.53 mm, f/2.92 to 4.44

- lens: US8212913B2/table-39
- source: US8212913B2
- example: Table 39, TABLE-US-00039 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.752 to 82.53
- f_number: 2.92 to 4.44
- half_field_deg: 38.57 to 2.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 4 aspheric surfaces. The focal length is 4.752 to 82.53 mm at f/2.92 to 4.44,
with a half field of 38.57 to 2.47 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.752 | 2.91585 | 38.5721 | 0.6 | 28.0698 | 6.799 | 5.2435 | 0.880862 |
| 2 | 32.9986 | 3.3118 | 6.2679 | 25.1697 | 4.0584 | 6.1143 | 11.1036 | 0.875073 |
| 3 | 82.5303 | 4.44405 | 2.4663 | 30.7096 | 2.1 | 19.8152 | 3.4581 | 0.884561 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.59842 | 1.15 | 2.2 / 24 | element 1 |
| 2 | 34.4796 | 5.1582 | 1.497 / 81.6 | element 2 |
| 3 | -352.90042 | 0.15 | air |  |
| 4 | 29.63743 | 3.7315 | 1.75367 / 48.2 | element 3 |
| 5 | 86.50685 | d5 | air |  |
| 6 | 93.63364 | 1.4 | 1.8047 / 41 | element 4, asphere |
| 7 | 7.29761 | 4.4 | air | asphere |
| 8 | -18.62041 | 0.8 | 1.725 / 54 | element 5 |
| 9 | 17.2413 | 0.9865 | air |  |
| 10 | 19.33656 | 1.4587 | 2.2 / 24 | element 6 |
| 11 | -363.93562 | 0.55 | 1.725 / 54 | element 7 |
| 12 | 151.08215 | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 7.20848 | 1.924 | 1.53675 / 65.6 | element 8 |
| 15 | 361.36121 | 2.5163 | air |  |
| 16 | 10.868 | 1.9556 | 1.71566 / 49 | element 9, asphere |
| 17 | -8.08887 | 0.4492 | 1.79373 / 34.4 | element 10 |
| 18 | 7.66859 | d18 | air |  |
| 19 | 11.95119 | 2.8874 | 1.4962 / 69.4 | element 11, asphere |
| 20 | -13.35872 | 0.5498 | 1.847 / 23.8 | element 12 |
| 21 | -21.36569 | d21 | air |  |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 9.54653E-05 | -1.48599E-06 | 9.88263E-09 | -2.5981E-11 |
| 7 | 0 | 6.45252E-05 | -8.51513E-07 | 2.14504E-08 | -1.43319E-09 |
| 16 | 0 | -4.16963E-04 | -8.9612E-06 | -2.32174E-07 | -7.30842E-09 |
| 19 | 0 | -5.84806E-05 | 1.59501E-06 | -2.21962E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.752 | mm | 0.019 | printed | TABLE-US-00039 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88071 | mm | 0.006 | printed | TABLE-US-00039 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5721 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00039 or the text next to it |
| f_2 | focal length | position 2 | 32.9986 | mm | 0.132 | printed | TABLE-US-00039 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87501 | mm | 0.0165 | printed | TABLE-US-00039 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.2679 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00039 or the text next to it |
| f_3 | focal length | position 3 | 82.5303 | mm | 0.33 | printed | TABLE-US-00039 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.88538 | mm | 0.0413 | printed | TABLE-US-00039 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.4663 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00039 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
