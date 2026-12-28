# Zoom lens, 10 elements, 5.269 to 12.37 mm, f/2.07 to 2.77

- lens: US8446520B2/embodiment-7
- source: US8446520B2
- example: Embodiment 7, TABLE-US-00020 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.269 to 12.37
- f_number: 2.07 to 2.77
- half_field_deg: 45.57 to 21.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 10 elements and 4 aspheric surfaces. The focal length is 5.269 to 12.37 mm at f/2.07 to 2.77,
with a half field of 45.57 to 21.03 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.2691 | 2.07001 | 45.5749 | 23.3636 | 5.0995 | 4.2965 | 4.0744 | 0.878004 |
| 2 | 8.0454 | 2.3545 | 31.4639 | 9.7995 | 4.5171 | 5.2005 | 5.5359 | 0.878432 |
| 3 | 12.3704 | 2.77182 | 21.0274 | 1.5 | 3 | 6.5542 | 7.9162 | 0.873532 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.156 | 1.85 | 1.74993 / 45.4 | element 1 |
| 2 | 7.58 | 3.853 | air | asphere |
| 3 | 12.455 | 2.1 | 1.92286 / 20.9 | element 2 |
| 4 | 17.841 | d4 | air |  |
| 5 | 13.348 | 2.255 | 1.80359 / 40.8 | element 3, asphere |
| 6 | -18.646 | 0.005 | 1.56732 / 42.8 | element 4 |
| 7 | -18.646 | 0.5 | 1.8061 / 33.3 | element 5 |
| 8 | 16.85 | d8 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 10.889 | 3 | 1.68863 / 52.8 | element 6, asphere |
| 11 | -48.295 | 0.582 | air |  |
| 12 | 11.196 | 1.713 | 1.83481 / 42.7 | element 7 |
| 13 | -12.55 | 0.005 | 1.56732 / 42.8 | element 8 |
| 14 | -12.55 | 0.439 | 1.71736 / 29.5 | element 9 |
| 15 | 5.796 | d15 | air |  |
| 16 | 15.383 | 1.364 | 1.60602 / 57.4 | element 10 |
| 17 | -289.018 | d17 | air | asphere |
| 18 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.85142 | 3.9691E-04 | -1.32061E-06 | 1.62746E-08 | -4.52082E-11 | 2.52047E-26 |
| 5 | 3.92686 | -2.2084E-04 | -6.53734E-06 | 1.49216E-07 | -7.69756E-09 | -7.32507E-28 |
| 10 | -0.106936 | -2.1374E-04 | 5.10378E-06 | -5.19377E-07 | 1.61556E-08 | 0 |
| 17 | 0 | 3.22743E-05 | 5.56174E-06 | -9.74806E-07 | 6.08346E-08 | -1.4695E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2691 | mm | 0.0211 | printed | TABLE-US-00020 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.878 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.5749 deg, position 1 | 4.625 | mm | 0.0925 | printed | TABLE-US-00020 or the text next to it |
| f_2 | focal length | position 2 | 8.0454 | mm | 0.0322 | printed | TABLE-US-00020 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87842 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 31.4639 deg, position 2 | 4.625 | mm | 0.0925 | printed | TABLE-US-00020 or the text next to it |
| f_3 | focal length | position 3 | 12.3704 | mm | 0.0495 | printed | TABLE-US-00020 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87352 | mm | 0.00619 | printed | TABLE-US-00020 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 21.0274 deg, position 3 | 4.625 | mm | 0.0925 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
