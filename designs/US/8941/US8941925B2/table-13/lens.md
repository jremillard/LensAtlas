# Zoom lens, 13 elements, 4.65 to 133.13 mm, f/3.5 to 6.3

- lens: US8941925B2/table-13
- source: US8941925B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.65 to 133.13
- f_number: 3.5 to 6.3
- half_field_deg: 39.9 to 1.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 13 elements and 8
aspheric surfaces. The focal length is 4.65 to 133.13 mm at f/3.5 to 6.3, with a half field of 39.9
to 1.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d23 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.65 | 3.5 | 39.9 | 0.5 | 22.95 | 4.226 | 2.148 | 3 | 1.128988 |
| 2 | 24.88 | 5.4 | 9 | 19.754 | 8.04 | 5.42 | 4.256 | 9.606 | 1.129133 |
| 3 | 133.13 | 6.3 | 1.7 | 33.346 | 0.607 | 2.229 | 18.073 | 5.117 | 1.135086 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.763 | 1 | 1.834 / 37.3 | element 1 |
| 2 | 25.447 | 4.07 | 1.437 / 95.1 | element 2 |
| 3 | -915.18 | 0.1 | air |  |
| 4 | 25.647 | 3.115 | 1.59282 / 68.6 | element 3 |
| 5 | 168.17 | d5 | air |  |
| 6 | 160 | 0.7 | 1.80139 / 45.5 | element 4, asphere |
| 7 | 6.438 | 2.565 | air | asphere |
| 8 | 241.109 | 0.96 | 1.84666 / 23.8 | element 5 |
| 9 | -68.089 | 0.933 | air |  |
| 10 | -12.394 | 0.6 | 1.7725 / 49.6 | element 6 |
| 11 | 27.839 | 0.05 | air |  |
| 12 | 15.175 | 1.494 | 1.94594 / 18 | element 7 |
| 13 | 99.287 | d13 | air |  |
| 14 | infinity | 0 | air | stop |
| 15 | 6.752 | 2.559 | 1.58913 / 61.2 | element 8, asphere |
| 16 | -18.432 | 0.1 | air | asphere |
| 17 | 23.74 | 1.962 | 1.59349 / 67 | element 9 |
| 18 | -23.74 | 0.5 | 1.91082 / 35.2 | element 10 |
| 19 | 5.98 | 0.618 | air |  |
| 20 | 10.071 | 1.827 | 1.5168 / 64.2 | element 11 |
| 21 | -9.336 | d21 | air |  |
| 22 | -17.157 | 0.9 | 1.4971 / 81.6 | element 12, asphere |
| 23 | 19.577 | d23 | air | asphere |
| 24 | 13.807 | 1.79 | 1.54358 / 55.7 | element 13, asphere |
| 25 | 87.76 | d25 | air | asphere |
| 26 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.053E-04 | -1.724E-06 | -2.256E-09 | 0 |
| 7 | 0 | 2.196E-04 | 4.016E-06 | 2.814E-07 | 0 |
| 15 | -1 | -2.53E-04 | -1.31E-05 | -7.718E-07 | -1.516E-07 |
| 16 | 0 | -2.137E-04 | -4.987E-06 | -3.406E-06 | 0 |
| 22 | 0 | -4.112E-04 | 1.721E-04 | -1.367E-05 | 3.495E-07 |
| 23 | 0 | -3.589E-04 | 1.246E-04 | -6.374E-06 | 0 |
| 24 | 0 | -3.388E-04 | -7.076E-06 | -2.408E-07 | -1.778E-08 |
| 25 | 0 | -4.836E-04 | -5.767E-06 | -6.39E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.65 | mm | 0.0186 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.13 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.9 deg, position 1 | 3.66 | mm | 0.0732 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 24.88 | mm | 0.0995 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.13 | mm | 0.0124 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.0 deg, position 2 | 3.85 | mm | 0.077 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 133.13 | mm | 0.533 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.13 | mm | 0.0666 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.7 deg, position 3 | 3.85 | mm | 0.077 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 3.35983): the printed height may be that of the image
  sensor, or a rounded field angle.
