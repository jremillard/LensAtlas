# Zoom lens, 9 elements, 5.14 to 14.83 mm, f/2.8 to 4.6

- lens: US8824059B2/table-1
- source: US8824059B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.14 to 14.83
- f_number: 2.8 to 4.6
- half_field_deg: 45.9 to 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Zoom lens system and optical
instrument using the same". It has 9 elements and 5 aspheric surfaces. The focal length is 5.14 to
14.83 mm at f/2.8 to 4.6, with a half field of 45.9 to 17.6 degrees. The table gives 3 positions.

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
| 1 | 5.14 | 2.8 | 45.9 | 6.822 | 22.449 | 9.264 | 0.528952 |
| 2 | 10 | 3.7 | 25.5 | 5.367 | 6.704 | 15.248 | 0.52583 |
| 3 | 14.83 | 4.6 | 17.6 | 5.091 | 1.333 | 20.989 | 0.524296 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.132 | 1.637 | 1.7725 / 49.6 | element 1 |
| 2 | 18.306 | 0.2 | 1.52972 / 42.7 | element 2 |
| 3 | 13.856 | 1.2 | air | asphere |
| 4 | 24.439 | 1.2 | 1.8042 / 46.5 | element 3 |
| 5 | 12.884 | 2.273 | air |  |
| 6 | 88.391 | 1.2 | 1.7493 / 51.1 | element 4 |
| 7 | 10.266 | d7 | air |  |
| 8 | 20.063 | 2.343 | 1.84666 / 23.8 | element 5 |
| 9 | 67.827 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 7.723 | 6.242 | 1.49283 / 82.7 | element 6, asphere |
| 12 | -51.491 | 0.256 | air | asphere |
| 13 | 15.679 | 2.216 | 1.497 / 81.6 | element 7 |
| 14 | -14.245 | 2.02 | 1.834 / 37.3 | element 8 |
| 15 | 10.242 | 0.271 | air |  |
| 16 | 13.326 | 2.256 | 1.51885 / 65.8 | element 9, asphere |
| 17 | -19.493 | d17 | air | asphere |
| 18 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.62 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -8.45E-05 | -5.227E-07 | 1.614E-10 |
| 11 | 0 | -6.956E-05 | -1.346E-06 | 0 |
| 12 | 0 | 3.684E-04 | -7.856E-06 | 2.109E-07 |
| 16 | 0 | 5.583E-04 | -1.339E-05 | 0 |
| 17 | 0 | 6.541E-04 | 7.907E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.9 deg, position 1 | 4.65 | mm | 0.093 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.5 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 14.83 | mm | 0.0593 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.00742 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.6 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
