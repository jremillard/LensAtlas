# Zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6

- lens: US9915811B2/table-39
- source: US9915811B2
- example: Table 39, TABLE-US-00039 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 43.87
- f_number: 4.6
- half_field_deg: 45.3 to 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system having first, second,
and fourth lens groups which move during zooming". It has 17 elements and 2 aspheric surfaces. The
focal length is 28.7 to 43.87 mm at f/4.6, with a half field of 45.3 to 32.3 degrees. The table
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
| 1 | 28.7 | 4.6 | 45.3 | 24.966 | 5.023 | 24.042 | 66.446426 |
| 2 | 35 | 4.6 | 38.9 | 15.369 | 9.721 | 15.855 | 74.633661 |
| 3 | 43.87 | 4.6 | 32.3 | 7.671 | 16.645 | 5.816 | 84.670795 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.638 | 2.41 | 1.7725 / 49.6 | element 1 |
| 2 | 27.2 | 0.2 | 1.52972 / 42.7 |  |
| 3 | 22.964 | 8.69 | air | asphere |
| 4 | 63.383 | 1.65 | 1.72916 / 54.7 | element 2 |
| 5 | 31.189 | 9.41 | air |  |
| 6 | -91.673 | 2.2 | 1.618 / 63.4 | element 3 |
| 7 | 45.953 | 5.16 | air |  |
| 8 | 52.898 | 8.33 | 1.6134 / 44.3 | element 4 |
| 9 | -134.937 | d9 | air |  |
| 10 | 57.22 | 3.52 | 1.58144 / 40.7 | element 5 |
| 11 | 185.088 | 2.3 | air |  |
| 12 | 136.444 | 1.5 | 1.8 / 29.9 | element 6 |
| 13 | 28.661 | 6.67 | 1.59551 / 39.2 | element 7 |
| 14 | -171.854 | 6.401 | air |  |
| 15 | 72.184 | 3.83 | 1.497 / 81.6 | element 8 |
| 16 | -115.495 | 1.57 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -91.231 | 1.5 | 1.816 / 46.6 | element 9 |
| 19 | 35.11 | 4.54 | 1.65412 / 39.7 | element 10 |
| 20 | -71.436 | 1.04 | air |  |
| 21 | -155.405 | 1.5 | 1.834 / 37.2 | element 11 |
| 22 | 71.692 | 0.94 | air |  |
| 23 | 66.334 | 2.68 | 1.80518 / 25.4 | element 12 |
| 24 | 418.671 | d24 | air |  |
| 25 | 34.105 | 5.65 | 1.8061 / 40.9 | element 13 |
| 26 | infinity | 1.5 | 1.83481 / 42.7 | element 14 |
| 27 | 21.976 | 11.61 | 1.497 / 81.6 | element 15 |
| 28 | -55.278 | 0.96 | air |  |
| 29 | -3249.477 | 0.2 | 1.52972 / 42.7 | asphere |
| 30 | -3249.477 | 1.76 | 1.834 / 37.2 | element 16 |
| 31 | 35.047 | 7.41 | 1.48749 / 70.2 | element 17 |
| 32 | -100.056 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.805E-06 | -3.972E-10 | 7.407E-13 | -2.875E-15 |
| 29 | 0 | -3.223E-06 | 1.193E-09 | -2.836E-12 | 3.893E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | TABLE-US-00039 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 66.45 | mm | 0.266 | printed | TABLE-US-00039 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.3 deg, position 1 | 27.8 | mm | 0.556 | printed | TABLE-US-00039 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00039 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 74.64 | mm | 0.299 | printed | TABLE-US-00039 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 38.9 deg, position 2 | 27.8 | mm | 0.556 | printed | TABLE-US-00039 or the text next to it |
| f_3 | focal length | position 3 | 43.87 | mm | 0.175 | printed | TABLE-US-00039 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 84.68 | mm | 0.339 | printed | TABLE-US-00039 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 32.3 deg, position 3 | 27.8 | mm | 0.556 | printed | TABLE-US-00039 or the text next to it |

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
