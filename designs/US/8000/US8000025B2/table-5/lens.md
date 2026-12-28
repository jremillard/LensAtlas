# Zoom lens, 12 elements, 4.343 to 48.624 mm, f/3.32 to 5.1

- lens: US8000025B2/table-5
- source: US8000025B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.343 to 48.624
- f_number: 3.32 to 5.1
- half_field_deg: 42.13 to 4.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 3 aspheric surfaces. The focal length is 4.343 to 48.624 mm at f/3.32 to 5.1,
with a half field of 42.13 to 4.15 degrees. The table gives 3 positions.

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
| 1 | 4.3435 | 3.32176 | 42.1252 | 0.3325 | 15.6779 | 3.7027 | 4.0398 | 0.885036 |
| 2 | 13.8635 | 4.29281 | 14.5274 | 9.1692 | 5.032 | 3.3848 | 8.6464 | 0.878775 |
| 3 | 48.6242 | 5.09761 | 4.1532 | 18.9873 | 1 | 12.5529 | 2.7587 | 0.880962 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.967 | 0.75 | 1.84666 / 23.8 | element 1 |
| 2 | 19.761 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 19.761 | 2.87 | 1.497 / 81.6 | element 3 |
| 4 | 113.143 | 0.15 | air |  |
| 5 | 20.523 | 2.172 | 1.72916 / 54.7 | element 4 |
| 6 | 66.072 | d6 | air |  |
| 7 | 42.984 | 0.4 | 1.883 / 40.8 | element 5 |
| 8 | 5.24 | 2.873 | air |  |
| 9 | -26.743 | 0.4 | 1.72916 / 54.7 | element 6 |
| 10 | 11.797 | 0.414 | air |  |
| 11 | 9.876 | 1.611 | 1.92286 / 20.9 | element 7 |
| 12 | 49.9 | d12 | air |  |
| 13 | infinity | 0.3 | air | stop |
| 14 | 4.351 | 1.715 | 1.497 / 81.6 | element 8 |
| 15 | 8241.759 | 1.156 | air |  |
| 16 | 8.178 | 1.399 | 1.80359 / 40.8 | element 9, asphere |
| 17 | 26.898 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | 26.898 | 0.4 | 1.84666 / 23.8 | element 11 |
| 19 | 5.128 | d19 | air |  |
| 20 | 11.581 | 1.578 | 1.51835 / 70.3 | element 12, asphere |
| 21 | -1903.051 | d21 | air | asphere |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 16 | 0.248612 | -1.72469E-03 | -2.47114E-04 | 8.90838E-05 | -3.12229E-05 | 5.32264E-06 | -4.63452E-07 | 1.59112E-08 |
| 20 | 0 | -8.09583E-04 | 7.87583E-05 | -9.48222E-06 | 1.69233E-07 | 1.30664E-08 | -4.30331E-10 | 0 |
| 21 | 0 | -8.68096E-04 | 8.93558E-05 | -1.40719E-05 | 7.56809E-07 | -2.21847E-08 | 3.91923E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3435 | mm | 0.0174 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.8852 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.1252 deg, position 1 | 3.48 | mm | 0.0696 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 13.8635 | mm | 0.0555 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.8791 | mm | 0.00693 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 48.6242 | mm | 0.194 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.88176 | mm | 0.0243 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
