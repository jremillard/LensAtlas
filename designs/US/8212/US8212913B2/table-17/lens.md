# Zoom lens, 12 elements, 4.75 to 82.741 mm, f/2.92 to 4.53

- lens: US8212913B2/table-17
- source: US8212913B2
- example: Table 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 82.741
- f_number: 2.92 to 4.53
- half_field_deg: 38.56 to 2.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 4 aspheric surfaces. The focal length is 4.75 to 82.741 mm at f/2.92 to 4.53,
with a half field of 38.56 to 2.46 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7498 | 2.91629 | 38.5639 | 0.6 | 28.1433 | 5.2303 | 5.7329 | 0.878872 |
| 2 | 32.8767 | 3.58178 | 6.2772 | 25.7365 | 2.8125 | 5.9886 | 11.8929 | 0.910243 |
| 3 | 82.7408 | 4.52707 | 2.4613 | 33.3146 | 1.2833 | 19.603 | 3.0057 | 1.229137 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.13135 | 1.15 | 1.84666 / 23.8 | element 1 |
| 2 | 31.95861 | 4.8124 | 1.497 / 81.6 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 30.38811 | 2.8874 | 1.62299 / 58.1 | element 3 |
| 5 | 73.0439 | d5 | air |  |
| 6 | 42.1733 | 0.7 | 1.90366 / 31.3 | element 4 |
| 7 | 7.26077 | 4.3028 | air |  |
| 8 | -27.15662 | 0.55 | 1.66547 / 55.2 | element 5, asphere |
| 9 | 23.12958 | 0.8334 | air | asphere |
| 10 | 16.95297 | 2 | 1.92286 / 20.9 | element 6 |
| 11 | -63.29959 | 0.55 | 1.83481 / 42.7 | element 7 |
| 12 | 68.72884 | d12 | air |  |
| 13 | infinity | 0.9625 | air | stop |
| 14 | 8.08916 | 1.8983 | 1.6968 / 55.5 | element 8 |
| 15 | 45.6531 | 2.2914 | air |  |
| 16 | 10.08033 | 1.4829 | 1.66547 / 55.2 | element 9, asphere |
| 17 | -24.83782 | 0.4492 | 1.71736 / 29.5 | element 10 |
| 18 | 6.71627 | d18 | air |  |
| 19 | 13.92874 | 2.8874 | 1.60602 / 57.4 | element 11, asphere |
| 20 | -9.81032 | 0.5498 | 1.68893 / 31.2 | element 12 |
| 21 | -37.6645 | d21 | air |  |
| 22 | infinity | 1.466 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 2.08057E-04 | -4.56459E-06 | -3.08046E-08 | 3.483E-10 |
| 9 | 0 | 1.54485E-04 | -4.79284E-06 | -6.0025E-08 | 1.12453E-09 |
| 16 | 0 | -3.95764E-04 | -6.28427E-06 | -2.8121E-07 | 3.38877E-09 |
| 19 | 0 | -2.59893E-05 | 1.89811E-06 | -2.31733E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7498 | mm | 0.019 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.87879 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5639 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 32.8767 | mm | 0.132 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.91012 | mm | 0.0164 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.2772 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 82.7408 | mm | 0.331 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.22909 | mm | 0.0414 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.4613 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
