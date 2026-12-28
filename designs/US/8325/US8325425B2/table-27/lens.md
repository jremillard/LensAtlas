# Zoom lens, 8 elements, 6.119 to 39.952 mm, f/3.12 to 5.46

- lens: US8325425B2/table-27
- source: US8325425B2
- example: Table 27, TABLE-US-00027 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.119 to 39.952
- f_number: 3.12 to 5.46
- half_field_deg: 34.84 to 5.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 4 aspheric surfaces. The focal length is 6.119 to 39.952 mm at f/3.12 to 5.46,
with a half field of 34.84 to 5.38 degrees. The table gives 3 positions.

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
| 1 | 6.1187 | 3.12003 | 34.8394 | 0.6 | 15.729 | 2.2919 | 5.3284 | 0.501071 |
| 2 | 12.9818 | 3.77592 | 16.8681 | 4.1205 | 4.5669 | 3.2444 | 7.8978 | 0.537118 |
| 3 | 39.9518 | 5.46453 | 5.3822 | 15.515 | 1 | 15.6615 | 1.7755 | 0.50593 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.56187 | 0.8 | 1.92286 / 20.9 | element 1 |
| 2 | 14.8127 | 3.2 | 1.72916 / 54.7 | element 2 |
| 3 | 158.733 | d3 | air |  |
| 4 | -59.17839 | 1.1 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.51137 | 1.1316 | air | asphere |
| 6 | 7.62681 | 1.7 | 1.94595 / 18 | element 4 |
| 7 | 14.57504 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.20287 | 2.5 | 1.85135 / 40.1 | element 5, asphere |
| 10 | 9.49076 | 0.4 | 1.92286 / 20.9 | element 6 |
| 11 | 3.47256 | 0.5 | air |  |
| 12 | 9.45232 | 1.5 | 1.7725 / 49.6 | element 7 |
| 13 | -630.0797 | d13 | air |  |
| 14 | 12.45881 | 1.8 | 1.62299 / 58.1 | element 8, asphere |
| 15 | -53.07139 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 7.16481E-05 | -9.20654E-07 | 9.31422E-09 | -1.08989E-11 |
| 5 | -1.96424 | 1.20304E-03 | -7.06323E-06 | 1.22887E-07 | 1.45469E-09 |
| 9 | -0.449892 | 1.71358E-04 | 2.95164E-05 | -5.81944E-06 | 6.34879E-07 |
| 14 | 0 | 3.68685E-05 | 7.2426E-06 | -3.15541E-07 | 5.13901E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.1187 | mm | 0.0245 | printed | TABLE-US-00027 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.50106 | mm | 0.006 | printed | TABLE-US-00027 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.8394 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00027 or the text next to it |
| f_2 | focal length | position 2 | 12.9818 | mm | 0.0519 | printed | TABLE-US-00027 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53718 | mm | 0.00649 | printed | TABLE-US-00027 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.8681 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00027 or the text next to it |
| f_3 | focal length | position 3 | 39.9518 | mm | 0.16 | printed | TABLE-US-00027 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.50627 | mm | 0.02 | printed | TABLE-US-00027 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.3822 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
