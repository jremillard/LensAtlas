# Zoom lens, 6 elements, 3.61 to 10.27 mm, f/3.5 to 6

- lens: US8514495B2/table-1
- source: US8514495B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.61 to 10.27
- f_number: 3.5 to 6
- half_field_deg: 36.8 to 12.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 6 elements and 6 aspheric
surfaces. The focal length is 3.61 to 10.27 mm at f/3.5 to 6, with a half field of 36.8 to 12.8
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 3.61 | 3.5 | 36.8 | 7.413 | 2.001 | 1.973 | 1.030241 |
| 2 | 5.21 | 4.3 | 25.4 | 4.689 | 4.689 | 2.009 | 1.030353 |
| 3 | 10.27 | 6 | 12.8 | 0.297 | 1.139 | 9.951 | 1.030459 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -144.433 | 0.5 | 1.6968 / 55.5 | element 1 |
| 2 | 3.085 | 0.928 | air |  |
| 3 | 7.992 | 4.226 | 1.63548 / 23.9 | element 2, asphere |
| 4 | 42.998 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 4.01 | 1.438 | 1.59201 / 67 | element 3, asphere |
| 7 | -7.647 | 0.4 | air | asphere |
| 8 | 9.822 | 0.688 | 1.60641 / 27.2 | element 4 |
| 9 | 3.194 | d9 | air |  |
| 10 | infinity | 0.986 | 1.54358 / 55.7 | element 5, asphere |
| 11 | -12.9 | d11 | air | asphere |
| 12 | 19.458 | 4.423 | 1.60641 / 27.2 | element 6 |
| 13 | 15 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.819E-03 | 2.222E-04 | -1.626E-05 | 4.628E-06 |
| 4 | 0 | -7.711E-04 | -1.197E-04 | 8.581E-05 | -1.169E-05 |
| 6 | 0 | -2.333E-03 | 0 | 0 | 0 |
| 7 | 0 | 1.971E-03 | 0 | 0 | 0 |
| 10 | 0 | -1.211E-03 | -1.135E-04 | 3.216E-05 | 0 |
| 11 | 0 | -1.423E-03 | -7.063E-05 | 2.382E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.61 | mm | 0.0144 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.03 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.8 deg, position 1 | 2.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 5.21 | mm | 0.0208 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.03 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.4 deg, position 2 | 2.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 10.27 | mm | 0.0411 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.03 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.8 deg, position 3 | 2.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
