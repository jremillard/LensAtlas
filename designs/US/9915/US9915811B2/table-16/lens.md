# Zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6

- lens: US9915811B2/table-16
- source: US9915811B2
- example: Table 16, TABLE-US-00016 in text.md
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
| 1 | 28.7 | 4.6 | 45.3 | 25.017 | 4.76 | 25.512 | 67.858842 |
| 2 | 35 | 4.6 | 39 | 15.078 | 9.11 | 16.772 | 76.599503 |
| 3 | 43.87 | 4.6 | 32.4 | 7.178 | 15.727 | 6.242 | 87.129257 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.231 | 3 | 1.816 / 46.6 | element 1 |
| 2 | 25.667 | 0.2 | 1.52972 / 42.7 |  |
| 3 | 21.526 | 9.05 | air | asphere |
| 4 | 61.714 | 1.65 | 1.72916 / 54.7 | element 2 |
| 5 | 35.265 | 9.01 | air |  |
| 6 | -73.925 | 1.65 | 1.618 / 63.4 | element 3 |
| 7 | 45.555 | 5.35 | air |  |
| 8 | 55.892 | 9.67 | 1.6134 / 44.3 | element 4 |
| 9 | -107.223 | d9 | air |  |
| 10 | 67.588 | 3.29 | 1.5927 / 35.3 | element 5 |
| 11 | 210.129 | 2.18 | air |  |
| 12 | 133.613 | 1.5 | 1.8 / 29.9 | element 6 |
| 13 | 30.653 | 6.61 | 1.59551 / 39.2 | element 7 |
| 14 | -170.797 | 6.487 | air |  |
| 15 | 60.717 | 4.2 | 1.43875 / 95 | element 8 |
| 16 | -113.763 | 1.45 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -153.492 | 1.5 | 1.816 / 46.6 | element 9 |
| 19 | 30.409 | 4.84 | 1.65412 / 39.7 | element 10 |
| 20 | -85.686 | 0.83 | air |  |
| 21 | -146.449 | 1.5 | 1.834 / 37.2 | element 11 |
| 22 | 88.637 | 0.84 | air |  |
| 23 | 72.008 | 2.18 | 1.80518 / 25.4 | element 12 |
| 24 | 218.003 | d24 | air |  |
| 25 | 33.784 | 6.3 | 1.762 / 40.1 | element 13 |
| 26 | infinity | 1.5 | 1.83481 / 42.7 | element 14 |
| 27 | 22.07 | 11.68 | 1.497 / 81.6 | element 15 |
| 28 | -54.28 | 0.75 | air |  |
| 29 | -4942.873 | 0.3 | 1.52972 / 42.7 | asphere |
| 30 | -4942.873 | 1.5 | 1.834 / 37.2 | element 16 |
| 31 | 37.317 | 7.17 | 1.48749 / 70.2 | element 17 |
| 32 | -102.018 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 3.705E-06 | -3.363E-10 | 2.667E-12 | -5.605E-15 |
| 29 | 0 | -3.038E-06 | 1.496E-09 | -4.796E-12 | 4.379E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 67.86 | mm | 0.271 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.3 deg, position 1 | 27.8 | mm | 0.556 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 76.6 | mm | 0.306 | printed | TABLE-US-00016 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 39.0 deg, position 2 | 27.8 | mm | 0.556 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 43.87 | mm | 0.175 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 87.13 | mm | 0.349 | printed | TABLE-US-00016 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 32.4 deg, position 3 | 27.8 | mm | 0.556 | printed | TABLE-US-00016 or the text next to it |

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
