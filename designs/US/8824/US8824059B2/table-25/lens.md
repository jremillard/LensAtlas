# Zoom lens, 9 elements, 5.14 to 14.8 mm, f/2.8 to 4.6

- lens: US8824059B2/table-25
- source: US8824059B2
- example: Table 25, TABLE-US-00025 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.14 to 14.8
- f_number: 2.8 to 4.6
- half_field_deg: 47.1 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Zoom lens system and optical
instrument using the same". It has 9 elements and 5 aspheric surfaces. The focal length is 5.14 to
14.8 mm at f/2.8 to 4.6, with a half field of 47.1 to 17.7 degrees. The table gives 3 positions.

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
| 1 | 5.14 | 2.8 | 47.1 | 3 | 22.715 | 10.612 | 0.530339 |
| 2 | 10 | 3.7 | 25.8 | 1.442 | 7.586 | 17.692 | 0.530854 |
| 3 | 14.8 | 4.6 | 17.7 | 1.242 | 2.431 | 24.185 | 0.529922 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.612 | 1.5 | 1.8042 / 46.5 | element 1 |
| 2 | 17.016 | 0.2 | 1.52972 / 42.7 | element 2 |
| 3 | 12.435 | 0.806 | air | asphere |
| 4 | 17.37 | 1.3 | 1.83481 / 42.7 | element 3 |
| 5 | 7.946 | 4.755 | air |  |
| 6 | 3687.143 | 1.3 | 1.7725 / 49.6 | element 4 |
| 7 | 18.154 | d7 | air |  |
| 8 | 17.059 | 2.685 | 1.84666 / 23.8 | element 5 |
| 9 | 105.104 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 8.303 | 4.667 | 1.4971 / 81.6 | element 6, asphere |
| 12 | 614.983 | 0.158 | air | asphere |
| 13 | 20.363 | 3.239 | 1.497 / 81.6 | element 7 |
| 14 | -14.892 | 2.02 | 1.834 / 37.3 | element 8 |
| 15 | 11.71 | 0.51 | air |  |
| 16 | 11.005 | 3.273 | 1.59891 / 65.2 | element 9, asphere |
| 17 | -21.331 | d17 | air | asphere |
| 18 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.62 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.048E-04 | -7.507E-07 | -7.366E-10 |
| 11 | 0 | -2.076E-05 | -9.827E-07 | 0 |
| 12 | 0 | 1.829E-04 | -2.536E-06 | 4.266E-08 |
| 16 | 0 | 9.436E-05 | -4.178E-06 | 0 |
| 17 | 0 | 3.574E-04 | 3.691E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | TABLE-US-00025 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.006 | printed | TABLE-US-00025 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.1 deg, position 1 | 4.65 | mm | 0.093 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | TABLE-US-00025 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.006 | printed | TABLE-US-00025 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.8 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00025 or the text next to it |
| f_3 | focal length | position 3 | 14.8 | mm | 0.0592 | printed | TABLE-US-00025 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.0074 | printed | TABLE-US-00025 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.7 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
