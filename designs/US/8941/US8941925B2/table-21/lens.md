# Zoom lens, 13 elements, 4.6 to 131.65 mm, f/3.4 to 5.7

- lens: US8941925B2/table-21
- source: US8941925B2
- example: Table 21, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.6 to 131.65
- f_number: 3.4 to 5.7
- half_field_deg: 40.2 to 1.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 13 elements and 10
aspheric surfaces. The focal length is 4.6 to 131.65 mm at f/3.4 to 5.7, with a half field of 40.2
to 1.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d22 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.6 | 3.4 | 40.2 | 0.5 | 20.235 | 2.758 | 2.8 | 4.553 | 1.124902 |
| 2 | 24.61 | 5.2 | 9 | 21.193 | 6.411 | 6.191 | 3.689 | 9.742 | 1.122004 |
| 3 | 131.65 | 5.7 | 1.7 | 36.969 | 0.595 | 2.153 | 14.7 | 6.46 | 1.116893 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.106 | 1.2 | 1.834 / 37.3 | element 1 |
| 2 | 25.975 | 3.867 | 1.437 / 95.1 | element 2 |
| 3 | 2072.123 | 0.1 | air |  |
| 4 | 27.591 | 2.923 | 1.59282 / 68.6 | element 3 |
| 5 | 205.675 | d5 | air |  |
| 6 | 23.356 | 0.7 | 1.8042 / 46.5 | element 4 |
| 7 | 5.248 | 3.145 | air |  |
| 8 | -14.217 | 0.8 | 1.75501 / 51.2 | element 5, asphere |
| 9 | 17.035 | 0.4 | air | asphere |
| 10 | 13.816 | 0.6 | 1.82999 / 45.3 | element 6 |
| 11 | 10.856 | 1.599 | 1.92286 / 20.9 | element 7 |
| 12 | 87.793 | d12 | air |  |
| 13 | infinity | 0 | air | stop |
| 14 | 6.689 | 2.716 | 1.58313 / 59.5 | element 8, asphere |
| 15 | -26.365 | 0.1 | air | asphere |
| 16 | 10.366 | 1.561 | 1.57146 / 57.7 | element 9 |
| 17 | -15.782 | 0.5 | 1.91082 / 35.2 | element 10 |
| 18 | 5.847 | 0.643 | air |  |
| 19 | 11.048 | 1.591 | 1.58313 / 59.5 | element 11, asphere |
| 20 | -11.623 | d20 | air | asphere |
| 21 | -24.619 | 0.8 | 1.75501 / 51.2 | element 12, asphere |
| 22 | 23.629 | d22 | air | asphere |
| 23 | 11.863 | 2.2 | 1.54358 / 55.7 | element 13, asphere |
| 24 | 173.559 | d24 | air | asphere |
| 25 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -8.226E-04 | -4.248E-06 | 2.355E-06 | -7.956E-08 |
| 9 | 0 | -7.621E-04 | 8.735E-06 | 2.04E-06 | -7.203E-08 |
| 14 | -1 | -1.168E-04 | -9.074E-06 | 4.438E-08 | -6.724E-08 |
| 15 | 0 | -2.755E-04 | 3.132E-06 | -1.749E-06 | 0 |
| 19 | 0 | 2.355E-04 | 4.099E-05 | 9.986E-07 | 0 |
| 20 | 0 | 3.069E-04 | 2.513E-05 | 2.058E-06 | 0 |
| 21 | 0 | -2.564E-04 | 1.422E-04 | -1.086E-05 | 1.806E-07 |
| 22 | 0 | -1.886E-04 | 1.147E-04 | -6.573E-06 | 0 |
| 23 | 0 | -5.074E-05 | 3.754E-06 | -7.97E-07 | 9.041E-09 |
| 24 | 0 | -6.235E-05 | 1.314E-06 | -9.75E-07 | 1.582E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.13 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.2 deg, position 1 | 3.66 | mm | 0.0732 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 24.61 | mm | 0.0984 | printed | TABLE-US-00021 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.12 | mm | 0.0123 | printed | TABLE-US-00021 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.0 deg, position 2 | 3.85 | mm | 0.077 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 131.65 | mm | 0.527 | printed | TABLE-US-00021 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.12 | mm | 0.0658 | printed | TABLE-US-00021 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.7 deg, position 3 | 3.85 | mm | 0.077 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 3.37867): the printed height may be that of the image
  sensor, or a rounded field angle.
