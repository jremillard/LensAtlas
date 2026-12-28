# Zoom lens, 12 elements, 4.301 to 47.407 mm, f/3.26 to 5.08

- lens: US8000025B2/table-20
- source: US8000025B2
- example: Table 20, TABLE-US-00020 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.301 to 47.407
- f_number: 3.26 to 5.08
- half_field_deg: 42.52 to 4.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 3 aspheric surfaces. The focal length is 4.301 to 47.407 mm at f/3.26 to
5.08, with a half field of 42.52 to 4.27 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.3008 | 3.26165 | 42.5203 | 0.3402 | 15.2947 | 3.8356 | 3.9057 | 0.882972 |
| 2 | 13.8156 | 4.24209 | 14.6148 | 8.9311 | 5.026 | 3.6957 | 8.5543 | 0.879779 |
| 3 | 47.4068 | 5.08129 | 4.2714 | 18.1547 | 1.2415 | 12.7992 | 2.9404 | 0.865418 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.609 | 0.757 | 1.92286 / 20.9 | element 1 |
| 2 | 22.129 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 22.129 | 2.858 | 1.497 / 81.6 | element 3 |
| 4 | 221.467 | 0.144 | air |  |
| 5 | 19.829 | 2.179 | 1.72916 / 54.7 | element 4 |
| 6 | 56.238 | d6 | air |  |
| 7 | 44.935 | 0.401 | 1.883 / 40.8 | element 5 |
| 8 | 5.19 | 2.941 | air |  |
| 9 | -28.986 | 0.399 | 1.7859 / 43.9 | element 6 |
| 10 | 12.335 | 0.475 | air |  |
| 11 | 10.207 | 1.343 | 1.94595 / 18 | element 7 |
| 12 | 47.995 | d12 | air |  |
| 13 | infinity | 0.3 | air | stop |
| 14 | 4.302 | 1.773 | 1.497 / 81.6 | element 8 |
| 15 | 6803.896 | 1.159 | air |  |
| 16 | 8.435 | 1.397 | 1.80359 / 40.8 | element 9, asphere |
| 17 | 49.889 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | 49.889 | 0.398 | 1.84666 / 23.8 | element 11 |
| 19 | 5.299 | d19 | air |  |
| 20 | 11.721 | 1.58 | 1.51835 / 70.3 | element 12, asphere |
| 21 | -1629.065 | d21 | air | asphere |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 16 | -0.126014 | -1.78233E-03 | -2.10674E-04 | 6.69814E-05 | -2.74048E-05 | 5.39168E-06 | -5.55222E-07 | 2.30211E-08 |
| 20 | 0 | -7.75064E-04 | 6.14125E-05 | -8.73167E-06 | 2.05005E-07 | 1.29818E-08 | -4.93909E-10 | 6.87949E-13 |
| 21 | 0 | -9.03803E-04 | 7.96172E-05 | -1.34273E-05 | 7.25544E-07 | -1.80856E-08 | 3.95732E-10 | -6.69981E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3008 | mm | 0.0172 | printed | TABLE-US-00020 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88315 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.5203 deg, position 1 | 3.5 | mm | 0.07 | printed | TABLE-US-00020 or the text next to it |
| f_2 | focal length | position 2 | 13.8156 | mm | 0.0553 | printed | TABLE-US-00020 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.88011 | mm | 0.00691 | printed | TABLE-US-00020 or the text next to it |
| f_3 | focal length | position 3 | 47.4068 | mm | 0.19 | printed | TABLE-US-00020 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.86611 | mm | 0.0237 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
