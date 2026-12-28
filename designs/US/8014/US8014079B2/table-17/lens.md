# Zoom lens, 9 elements, 4.657 to 34.936 mm, f/3.48 to 6.1

- lens: US8014079B2/table-17
- source: US8014079B2
- example: Table 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.657 to 34.936
- f_number: 3.48 to 6.1
- half_field_deg: 41.18 to 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 9 elements and 6 aspheric surfaces. The focal length is 4.657 to 34.936 mm at f/3.48 to 6.1,
with a half field of 41.18 to 6.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.6572 | 3.48399 | 41.1832 | 0.33 | 11.4357 | 5.4425 | 3.9428 | 0.515463 |
| 2 | 12.7592 | 4.88905 | 16.7027 | 6.4457 | 4.9402 | 11.4817 | 4.2045 | 0.551588 |
| 3 | 34.9357 | 6.10072 | 6.2968 | 13 | 0.89 | 17.0872 | 3.5954 | 0.596166 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.5903 | 0.1 | 1.84666 / 23.8 | element 1 |
| 2 | 12.051 | 2.9037 | 1.68863 / 52.8 | element 2 |
| 3 | -330.72 | d3 | air | asphere |
| 4 | 271.7407 | 0.1 | 1.8047 / 41 | element 3 |
| 5 | 4.4773 | 2.7366 | air | asphere |
| 6 | -13.3466 | 0.1 | 1.816 / 46.6 | element 4 |
| 7 | 50.6929 | 0.2447 | air |  |
| 8 | 13.7335 | 0.782 | 1.94595 / 18 | element 5 |
| 9 | -155.6815 | d9 | air |  |
| 10 | infinity | 0.3 | air | stop |
| 11 | 4.5136 | 2.8532 | 1.51835 / 70.3 | element 6, asphere |
| 12 | -14.4482 | 0.1129 | air | asphere |
| 13 | 5.0862 | 0.806 | 1.6172 / 54.1 | element 7 |
| 14 | 8.1889 | 0.1 | 1.84666 / 23.8 | element 8 |
| 15 | 3.6598 | d15 | air |  |
| 16 | 12.8237 | 1.221 | 1.51835 / 70.3 | element 9, asphere |
| 17 | -96.3081 | d17 | air | asphere |
| 18 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.28372E-07 | 1.08244E-06 | -4.68071E-08 | 1.08013E-09 | -1.30881E-11 | 6.55908E-14 |
| 5 | 0 | -4.71832E-04 | -6.58602E-06 | 2.20339E-06 | -5.35942E-07 | 3.89081E-08 | -1.21974E-09 |
| 11 | 0 | -7.78498E-04 | 1.25451E-04 | -3.94153E-05 | 6.86397E-06 | 1.88044E-07 | -1.05854E-07 |
| 12 | 0 | 1.54352E-03 | 2.14554E-04 | -6.81651E-05 | 1.82498E-05 | -1.58009E-06 | 5.81997E-09 |
| 16 | 0 | 2.30584E-04 | -3.36495E-05 | 3.01234E-06 | -6.81404E-08 | 0 | 0 |
| 17 | 0 | 4.61443E-04 | -7.27211E-05 | 4.89642E-06 | -1.04313E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6572 | mm | 0.0186 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.51553 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.1832 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 12.7592 | mm | 0.051 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.55177 | mm | 0.00638 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 34.9357 | mm | 0.14 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59663 | mm | 0.0175 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
