# Zoom lens, 7 elements, 5.786 to 26.8 mm, f/3.03 to 6.53

- lens: US8149514B2/table-42
- source: US8149514B2
- example: Table 42, TABLE-US-00042 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.786 to 26.8
- f_number: 3.03 to 6.53
- half_field_deg: 35.33 to 8.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 5 aspheric surfaces. The focal length is 5.786 to 26.8 mm at f/3.03 to 6.53,
with a half field of 35.33 to 8.08 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.7864 | 3.02921 | 35.3303 | 14.1463 | 2.636 | 4.2965 | 0.401608 |
| 2 | 11.4767 | 4.55167 | 18.1967 | 5.2646 | 8.5161 | 4.0154 | 0.346581 |
| 3 | 26.7998 | 6.53395 | 8.0769 | 0.2 | 23.1569 | 2.6861 | 0.399819 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.8804 | 1.06 | 1.8528 / 39 | element 1 |
| 2 | 6.23376 | 1.504 | air | asphere |
| 3 | 8.46665 | 1.75 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 14.381 | d4 | air |  |
| 5 | 6.1523 | 1.8816 | 1.68863 / 52.8 | element 3, asphere |
| 6 | -32.24219 | 0.1 | air |  |
| 7 | 8.16407 | 1.4133 | 1.83481 / 42.7 | element 4 |
| 8 | -7.68828 | 0.01 | 1.56732 / 42.8 | element 5 |
| 9 | -7.68828 | 0.4 | 1.71736 / 29.5 | element 6 |
| 10 | 3.50287 | 0.985 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -35.85802 | 1.334 | 1.68863 / 52.8 | element 7, asphere |
| 13 | -10.1698 | d13 | air | asphere |
| 14 | infinity | 0.28 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.45141 | 7.96134E-04 | 4.37615E-06 | -3.49951E-06 | 2.82588E-07 | -9.66903E-09 | 1.1904E-10 |
| 3 | 0 | 1.49295E-04 | 1.49208E-06 | -2.19105E-06 | 1.69875E-07 | -5.56163E-09 | 6.49477E-11 |
| 5 | 0 | -8.65393E-04 | -1.02618E-05 | -2.85667E-07 | -1.61372E-07 | 3.2973E-08 | -1.69534E-09 |
| 12 | 0 | 6.56179E-04 | -9.84731E-08 | -1.07336E-06 | 1.54031E-07 | -4.49727E-09 | 0 |
| 13 | 0 | 8.30977E-04 | -9.79112E-06 | 1.21591E-06 | 1.19379E-08 | -1.54444E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.7864 | mm | 0.0231 | printed | TABLE-US-00042 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.40164 | mm | 0.006 | printed | TABLE-US-00042 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.3303 deg, position 1 | 3.8 | mm | 0.076 | printed | TABLE-US-00042 or the text next to it |
| f_2 | focal length | position 2 | 11.4767 | mm | 0.0459 | printed | TABLE-US-00042 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.34662 | mm | 0.006 | printed | TABLE-US-00042 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.1967 deg, position 2 | 3.8 | mm | 0.076 | printed | TABLE-US-00042 or the text next to it |
| f_3 | focal length | position 3 | 26.7998 | mm | 0.107 | printed | TABLE-US-00042 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.39982 | mm | 0.0134 | printed | TABLE-US-00042 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.0769 deg, position 3 | 3.8 | mm | 0.076 | printed | TABLE-US-00042 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
