# Zoom lens, 17 elements, 12.438 to 98.119 mm, f/4.14 to 4.15

- lens: US10690895B2/example-9
- source: US10690895B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.438 to 98.119
- f_number: 4.14 to 4.15
- half_field_deg: 40.6 to 6.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 17 elements and 6 aspheric surfaces. The focal length is 12.438 to 98.119 mm at f/4.14
to 4.15, with a half field of 40.6 to 6.05 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.438 | 4.144 | 40.6 | 0.6 | 34.928 | 2.4 | 4.485 | 17.012 |
| 2 | 34.965 | 4.128 | 16.7 | 22.3 | 12.189 | 9.868 | 12.915 | 18.052 |
| 3 | 98.119 | 4.147 | 6.05 | 51.61 | 1.321 | 17.863 | 12.627 | 19.805 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90 | 2.3 | 1.85478 / 24.8 | element 1 |
| 2 | 65.592 | 7.382 | 1.53775 / 74.7 | element 2 |
| 3 | 800 | 0.15 | air |  |
| 4 | 63 | 5.131 | 1.53775 / 74.7 | element 3 |
| 5 | 173.762 | d5 | air |  |
| 6 | 464.875 | 1.5 | 1.88202 / 37.22 | element 4, asphere |
| 7 | 14.784 | 7.45 | air | asphere |
| 8 | -20.119 | 1.2 | 1.618 / 63.4 | element 5 |
| 9 | 35.728 | 5 | 2.00069 / 25.46 | element 6 |
| 10 | -33.69 | 1.914 | air |  |
| 11 | -19.739 | 1.3 | 1.88202 / 37.22 | element 7 |
| 12 | -42.267 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 23 | 5 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -262.448 | 3.259 | air | asphere |
| 16 | 48 | 3.715 | 1.53775 / 74.7 | element 9 |
| 17 | -44.5 | 0.4 | air |  |
| 18 | 85.095 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 15.097 | 3.279 | 1.48749 / 70.23 | element 11 |
| 20 | 45.596 | 1.2 | air |  |
| 21 | 23.87 | 0.8 | 1.85478 / 24.8 | element 12 |
| 22 | 17.905 | 5.079 | 1.58313 / 59.38 | element 13 |
| 23 | -53.454 | d23 | air | asphere |
| 24 | 155.034 | 0.9 | 1.83481 / 42.73 | element 14 |
| 25 | 10.571 | 3.278 | 1.80809 / 22.76 | element 15 |
| 26 | 17.967 | d26 | air |  |
| 27 | 59.278 | 9.078 | 1.497 / 81.54 | element 16, asphere |
| 28 | -17.171 | 1.3 | 2.001 / 29.13 | element 17 |
| 29 | -22.118 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -5.5689E-06 | 1.3408E-07 | -4.4733E-10 | 7.1015E-13 |
| 7 | 0 | -3.7E-05 | 6.4243E-08 | 1E-11 | 2.2609E-12 |
| 14 | 0 | -5.3982E-06 | -2.45E-08 | 2.2E-11 | -3.0015E-14 |
| 15 | 0 | 2.4015E-05 | -2.9581E-08 | 2.3042E-11 | 0 |
| 23 | 0 | 9.6902E-06 | 1.3598E-08 | -1.8927E-12 | 3.3501E-13 |
| 27 | 0 | -3.7E-06 | 3.8872E-08 | -3.7481E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.438 | mm | 0.0498 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.012 | mm | 0.068 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 34.965 | mm | 0.14 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18.052 | mm | 0.0722 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 98.119 | mm | 0.392 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 19.805 | mm | 0.0792 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
