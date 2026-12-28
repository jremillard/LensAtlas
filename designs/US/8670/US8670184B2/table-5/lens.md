# Zoom lens, 5 elements, 4.06 to 24.55 mm, f/3.5 to 6.5

- lens: US8670184B2/table-5
- source: US8670184B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.06 to 24.55
- f_number: 3.5 to 6.5
- half_field_deg: 44.3 to 8.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging apparatus
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 4.06 to
24.55 mm at f/3.5 to 6.5, with a half field of 44.3 to 8.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.06 | 3.5 | 44.3 | 19.783 | 3.095 | 3.444 | 0.590942 |
| 2 | 10.23 | 5.5 | 20.8 | 6.22 | 10.855 | 3.474 | 0.588564 |
| 3 | 24.55 | 6.5 | 8.9 | 0.911 | 29.033 | 3.979 | 0.587437 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.665 | 0.6 | 1.72916 / 54.7 | element 1, asphere |
| 2 | 6.449 | 2.272 | air | asphere |
| 3 | 8.859 | 1.902 | 1.63548 / 23.9 | element 2, asphere |
| 4 | 19.555 | d4 | air | asphere |
| 5 | infinity | 0.55 | air | stop |
| 6 | 5.3 | 2.468 | 1.4971 / 81.6 | element 3, asphere |
| 7 | -10.373 | 0.05 | air | asphere |
| 8 | 8.585 | 2.086 | 1.63548 / 23.9 | element 4, asphere |
| 9 | 3.623 | d9 | air | asphere |
| 10 | 33.384 | 1.9 | 1.54358 / 55.7 | element 5, asphere |
| 11 | -17.212 | d11 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.56 | air |  |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.733E-04 | -9.457E-06 | 4.566E-08 | 0 |
| 2 | 0 | -2.616E-04 | 2.795E-05 | -1.254E-07 | -1.183E-08 |
| 3 | 0 | -9.609E-04 | 2.173E-06 | 7.66E-07 | -1.606E-08 |
| 4 | 0 | -5.727E-04 | -9.279E-06 | 7.873E-07 | -1.704E-08 |
| 6 | -4.004 | 2.546E-03 | -5.515E-05 | -1.155E-06 | 0 |
| 7 | 0 | 2.011E-03 | -1.536E-04 | 3.508E-06 | 0 |
| 8 | 0 | 6.914E-05 | -3.458E-05 | -8.442E-06 | 5.878E-07 |
| 9 | 0 | -2.451E-03 | 4.014E-04 | -7.051E-05 | 3.98E-06 |
| 10 | 0 | 7.746E-04 | -3.658E-05 | 1.756E-06 | -2.728E-08 |
| 11 | 0 | 1.183E-03 | -6.004E-05 | 2.729E-06 | -4.476E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.06 | mm | 0.0162 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.3 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 10.23 | mm | 0.0409 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.8 deg, position 2 | 3.86 | mm | 0.0772 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 24.55 | mm | 0.0982 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0123 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.9 deg, position 3 | 3.86 | mm | 0.0772 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
