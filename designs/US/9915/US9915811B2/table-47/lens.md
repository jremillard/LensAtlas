# Zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6

- lens: US9915811B2/table-47
- source: US9915811B2
- example: Table 47, TABLE-US-00047 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 43.87
- f_number: 4.6
- half_field_deg: 45.3 to 32.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system having first, second,
and fourth lens groups which move during zooming". It has 17 elements and 2 aspheric surfaces. The
focal length is 28.7 to 43.87 mm at f/4.6, with a half field of 45.3 to 32.4 degrees. The table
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
| 1 | 28.7 | 4.6 | 45.3 | 22.663 | 5.07 | 25.477 | 67.499475 |
| 2 | 35 | 4.6 | 39 | 12.979 | 9.214 | 16.534 | 76.443007 |
| 3 | 43.87 | 4.6 | 32.4 | 5.314 | 15.555 | 5.82 | 87.158251 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.035 | 2.05 | 1.816 / 46.6 | element 1 |
| 2 | 27.2 | 0.2 | 1.52972 / 42.7 |  |
| 3 | 22.725 | 7.81 | air | asphere |
| 4 | 50.349 | 1.69 | 1.6968 / 55.5 | element 2 |
| 5 | 28.771 | 10.29 | air |  |
| 6 | -75.682 | 2 | 1.618 / 63.4 | element 3 |
| 7 | 47.104 | 6.03 | air |  |
| 8 | 55.387 | 8.41 | 1.56732 / 42.8 | element 4 |
| 9 | -115.424 | d9 | air |  |
| 10 | 64.953 | 3.02 | 1.72825 / 28.5 | element 5 |
| 11 | 137.231 | 2.45 | air |  |
| 12 | 125.689 | 1.5 | 1.80518 / 25.4 | element 6 |
| 13 | 29.943 | 6.55 | 1.5927 / 35.3 | element 7 |
| 14 | -157.141 | 6.38 | air |  |
| 15 | 63.925 | 3.94 | 1.497 / 81.6 | element 8 |
| 16 | -126.239 | 1.63 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -81.989 | 1.5 | 1.83481 / 42.7 | element 9 |
| 19 | 35.152 | 4.87 | 1.6398 / 34.5 | element 10 |
| 20 | -56.288 | 0.73 | air |  |
| 21 | -173.24 | 1.5 | 1.801 / 35 | element 11 |
| 22 | 73.769 | 0.87 | air |  |
| 23 | 63.476 | 2.4 | 1.69895 / 30.1 | element 12 |
| 24 | 317.385 | d24 | air |  |
| 25 | 35.772 | 6.55 | 1.6516 / 58.5 | element 13 |
| 26 | -2500 | 1.53 | 1.72916 / 54.7 | element 14 |
| 27 | 21.95 | 12.15 | 1.497 / 81.6 | element 15 |
| 28 | -50.109 | 0.75 | air |  |
| 29 | -4801.325 | 0.3 | 1.52972 / 42.7 | asphere |
| 30 | -4801.325 | 1.59 | 1.834 / 37.2 | element 16 |
| 31 | 40.334 | 6.6 | 1.48749 / 70.2 | element 17 |
| 32 | -143.721 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.545E-06 | -3.779E-10 | -1.557E-13 | -2.334E-15 |
| 29 | 0 | -3.479E-06 | 1.487E-09 | -6.826E-12 | 4.835E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | TABLE-US-00047 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 67.5 | mm | 0.27 | printed | TABLE-US-00047 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.3 deg, position 1 | 27.8 | mm | 0.556 | printed | TABLE-US-00047 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00047 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 76.44 | mm | 0.306 | printed | TABLE-US-00047 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 39.0 deg, position 2 | 27.8 | mm | 0.556 | printed | TABLE-US-00047 or the text next to it |
| f_3 | focal length | position 3 | 43.87 | mm | 0.175 | printed | TABLE-US-00047 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 87.16 | mm | 0.349 | printed | TABLE-US-00047 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 32.4 deg, position 3 | 27.8 | mm | 0.556 | printed | TABLE-US-00047 or the text next to it |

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
