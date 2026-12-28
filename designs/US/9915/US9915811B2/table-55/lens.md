# Zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6

- lens: US9915811B2/table-55
- source: US9915811B2
- example: Table 55, TABLE-US-00055 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 43.87
- f_number: 4.6
- half_field_deg: 45.3 to 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system having first, second,
and fourth lens groups which move during zooming". It has 17 elements and 2 aspheric surfaces. The
focal length is 28.7 to 43.87 mm at f/4.6, with a half field of 45.3 to 32.5 degrees. The table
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
| 1 | 28.7 | 4.6 | 45.3 | 21.417 | 4.96 | 25.165 | 67.224821 |
| 2 | 35 | 4.6 | 39 | 12.373 | 8.299 | 16.21 | 76.181258 |
| 3 | 43.87 | 4.6 | 32.5 | 5.438 | 13.793 | 5.816 | 86.57571 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.215 | 2.05 | 1.804 / 46.6 | element 1 |
| 2 | 27.2 | 0.2 | 1.52972 / 42.7 |  |
| 3 | 22.791 | 7.42 | air | asphere |
| 4 | 48.604 | 1.65 | 1.755 / 52.3 | element 2 |
| 5 | 26.347 | 10.51 | air |  |
| 6 | -78.561 | 1.8 | 1.618 / 63.4 | element 3 |
| 7 | 49.1 | 6.05 | air |  |
| 8 | 55.131 | 8.67 | 1.60562 / 43.7 | element 4 |
| 9 | -129.547 | d9 | air |  |
| 10 | 55.088 | 4.36 | 1.54072 / 47.2 | element 5 |
| 11 | 234.815 | 2.15 | air |  |
| 12 | 135.804 | 1.5 | 1.8 / 29.9 | element 6 |
| 13 | 28.463 | 7.03 | 1.59551 / 39.2 | element 7 |
| 14 | -139.912 | 6.058 | air |  |
| 15 | 70.833 | 3.73 | 1.497 / 81.6 | element 8 |
| 16 | -141.899 | 1.71 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -93.73 | 1.5 | 1.83481 / 42.7 | element 9 |
| 19 | 37.144 | 4.69 | 1.58144 / 40.7 | element 10 |
| 20 | -59.43 | 0.8 | air |  |
| 21 | -168.561 | 1.5 | 1.83481 / 42.7 | element 11 |
| 22 | 62.147 | 0.94 | air |  |
| 23 | 59.027 | 2.5 | 1.80518 / 25.4 | element 12 |
| 24 | 405.068 | d24 | air |  |
| 25 | 34.602 | 6.82 | 1.80518 / 25.4 | element 13 |
| 26 | infinity | 1.5 | 1.8 / 29.9 | element 14 |
| 27 | 21.95 | 11.44 | 1.497 / 81.6 | element 15 |
| 28 | -61.136 | 0.8 | air |  |
| 29 | -3333.333 | 0.2 | 1.52972 / 42.7 | asphere |
| 30 | -3333.333 | 1.5 | 1.801 / 35 | element 16 |
| 31 | 32.929 | 7.59 | 1.48749 / 70.2 | element 17 |
| 32 | -98.355 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.883E-06 | -8.451E-10 | -3.721E-13 | -2.515E-15 |
| 29 | 0 | -3.131E-06 | -4.836E-10 | 2.992E-12 | 1.824E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | TABLE-US-00055 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 67.22 | mm | 0.269 | printed | TABLE-US-00055 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.3 deg, position 1 | 27.8 | mm | 0.556 | printed | TABLE-US-00055 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00055 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 76.18 | mm | 0.305 | printed | TABLE-US-00055 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 39.0 deg, position 2 | 27.8 | mm | 0.556 | printed | TABLE-US-00055 or the text next to it |
| f_3 | focal length | position 3 | 43.87 | mm | 0.175 | printed | TABLE-US-00055 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 86.57 | mm | 0.346 | printed | TABLE-US-00055 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 32.5 deg, position 3 | 27.8 | mm | 0.556 | printed | TABLE-US-00055 or the text next to it |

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
