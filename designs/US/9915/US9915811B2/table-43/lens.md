# Zoom lens, 17 elements, 28.7 to 44.06 mm, f/4.6

- lens: US9915811B2/table-43
- source: US9915811B2
- example: Table 43, TABLE-US-00043 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 44.06
- f_number: 4.6
- half_field_deg: 45.3 to 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system having first, second,
and fourth lens groups which move during zooming". It has 17 elements and 2 aspheric surfaces. The
focal length is 28.7 to 44.06 mm at f/4.6, with a half field of 45.3 to 32.3 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d17 | d24 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 28.7 | 4.6 | 45.3 | 23.647 | 5.361 | 24.461 | 66.068483 |
| 2 | 35 | 4.6 | 38.9 | 14.287 | 10.056 | 15.465 | 74.196898 |
| 3 | 44.06 | 4.6 | 32.3 | 6.365 | 15.408 | 5.816 | 85.939606 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.358 | 2.53 | 1.816 / 46.6 | element 1 |
| 2 | 27.2 | 0.2 | 1.52972 / 42.7 |  |
| 3 | 22.966 | 7.56 | air | asphere |
| 4 | 50.109 | 1.65 | 1.7725 / 49.6 | element 2 |
| 5 | 28.613 | 10.5 | air |  |
| 6 | -79.656 | 2.5 | 1.64 / 60.1 | element 3 |
| 7 | 49.679 | 5.57 | air |  |
| 8 | 55.019 | 8.85 | 1.59551 / 39.2 | element 4 |
| 9 | -121.594 | d9 | air |  |
| 10 | 63.182 | 4 | 1.62588 / 35.7 | element 5 |
| 11 | 157.222 | 2.67 | air |  |
| 12 | 97.531 | 1.73 | 1.80518 / 25.4 | element 6 |
| 13 | 28.966 | 6.85 | 1.60342 / 38 | element 7 |
| 14 | -134.949 | 5.847 | air |  |
| 15 | 82.219 | 3.43 | 1.497 / 81.6 | element 8 |
| 16 | -165.107 | 1.73 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -87.197 | 1.5 | 1.83481 / 42.7 | element 9 |
| 19 | 38.016 | 4.54 | 1.6398 / 34.5 | element 10 |
| 20 | -65.237 | 0.8 | air |  |
| 21 | -174.206 | 1.5 | 1.801 / 35 | element 11 |
| 22 | 74.279 | 0.89 | air |  |
| 23 | 65.982 | 2.19 | 1.80518 / 25.4 | element 12 |
| 24 | 229.516 | d24 | air |  |
| 25 | 33.851 | 5.65 | 1.8061 / 33.3 | element 13 |
| 26 | infinity | 1.5 | 1.834 / 37.2 | element 14 |
| 27 | 22.014 | 11.52 | 1.497 / 81.6 | element 15 |
| 28 | -58.817 | 0.75 | air |  |
| 29 | -4773.318 | 0.2 | 1.52972 / 42.7 | asphere |
| 30 | -4773.318 | 1.5 | 1.834 / 37.2 | element 16 |
| 31 | 34.332 | 7.59 | 1.48749 / 70.2 | element 17 |
| 32 | -87.843 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.739E-06 | -5.024E-10 | 8.817E-14 | -2.066E-15 |
| 29 | 0 | -2.973E-06 | 6.725E-10 | -1.17E-12 | 3.312E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | TABLE-US-00043 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 66.07 | mm | 0.264 | printed | TABLE-US-00043 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.3 deg, position 1 | 27.8 | mm | 0.556 | printed | TABLE-US-00043 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00043 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 74.19 | mm | 0.297 | printed | TABLE-US-00043 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 38.9 deg, position 2 | 27.8 | mm | 0.556 | printed | TABLE-US-00043 or the text next to it |
| f_3 | focal length | position 3 | 44.06 | mm | 0.176 | printed | TABLE-US-00043 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 85.94 | mm | 0.344 | printed | TABLE-US-00043 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 32.3 deg, position 3 | 27.8 | mm | 0.556 | printed | TABLE-US-00043 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, which surfaces belong to an element.
- The thin layers (n 1.52972) at surfaces 2 and 29 are aspheric resin layers on glass, not separate
  lenses.
