# Zoom lens, 8 elements, 4.581 to 22 mm, f/3.34 to 6.23

- lens: US8325424B2/table-2
- source: US8325424B2
- example: Table 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.581 to 22
- f_number: 3.34 to 6.23
- half_field_deg: 42.97 to 9.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 3 aspheric surfaces. The focal length is 4.581 to 22 mm at f/3.34 to 6.23,
with a half field of 42.97 to 9.79 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.5807 | 3.33997 | 42.9736 | 0.5 | 15.4856 | 1.886 | 5.0667 | 0.519088 |
| 2 | 9.4609 | 4.26195 | 21.6329 | 7.9401 | 7.7577 | 6.9437 | 3.8205 | 0.463652 |
| 3 | 21.9997 | 6.23446 | 9.795 | 13.0837 | 1.45 | 15.4487 | 2.5245 | 0.499921 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.84177 | 0.8 | 1.84666 / 23.8 | element 1 |
| 2 | 22.99333 | 3.2 | 1.72916 / 54.7 | element 2 |
| 3 | -7811.049 | d3 | air |  |
| 4 | -58.44512 | 1.2 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.19121 | 1.6794 | air | asphere |
| 6 | 8.20411 | 1.7 | 1.94595 / 18 | element 4 |
| 7 | 16.4195 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.44243 | 2.5 | 1.77377 / 47.2 | element 5, asphere |
| 10 | 793.4287 | 0.4 | 1.80518 / 25.5 | element 6 |
| 11 | 4.01346 | 0.5 | air |  |
| 12 | 15.48439 | 1.8 | 1.72916 / 54.7 | element 7 |
| 13 | -12.85234 | d13 | air |  |
| 14 | 121.928 | 1.8 | 1.58913 / 61.3 | element 8 |
| 15 | -16.82223 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 9.54547E-05 | -6.85975E-07 | 0 | 0 |
| 5 | -3.14137 | 2.36281E-03 | -5.94676E-05 | 1.73729E-06 | -2.29781E-08 |
| 9 | -0.274176 | -2.89782E-04 | -1.87247E-05 | 1.84381E-06 | 2.49143E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5807 | mm | 0.0183 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.51919 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.9736 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 9.4609 | mm | 0.0378 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.46391 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.6329 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 21.9997 | mm | 0.088 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.50046 | mm | 0.011 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.795 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
