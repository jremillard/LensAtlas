# Zoom lens, 12 elements, 4.307 to 47.436 mm, f/3.3 to 5.09

- lens: US8000025B2/table-42
- source: US8000025B2
- example: Table 42, TABLE-US-00042 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.307 to 47.436
- f_number: 3.3 to 5.09
- half_field_deg: 42.34 to 4.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 3 aspheric surfaces. The focal length is 4.307 to 47.436 mm at f/3.3 to 5.09,
with a half field of 42.34 to 4.26 degrees. The table gives 3 positions.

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
| 1 | 4.3066 | 3.30024 | 42.3363 | 0.3224 | 15.7053 | 3.7902 | 3.8772 | 0.878649 |
| 2 | 13.8459 | 4.29885 | 14.5427 | 8.9809 | 4.8375 | 3.4857 | 8.6283 | 0.872909 |
| 3 | 47.4361 | 5.09193 | 4.2584 | 18.8488 | 1 | 12.4922 | 2.8833 | 0.873549 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.048 | 0.75 | 1.84666 / 23.8 | element 1 |
| 2 | 19.791 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 19.791 | 2.87 | 1.497 / 81.6 | element 3 |
| 4 | 110.531 | 0.15 | air |  |
| 5 | 20.533 | 2.172 | 1.72916 / 54.7 | element 4 |
| 6 | 66.954 | d6 | air |  |
| 7 | 42.41 | 0.4 | 1.883 / 40.8 | element 5 |
| 8 | 5.232 | 2.92 | air |  |
| 9 | -26.606 | 0.4 | 1.72916 / 54.7 | element 6 |
| 10 | 11.774 | 0.414 | air |  |
| 11 | 9.85 | 1.525 | 1.92286 / 20.9 | element 7 |
| 12 | 49.899 | d12 | air |  |
| 13 | infinity | 0.3 | air | stop |
| 14 | 4.341 | 1.715 | 1.497 / 81.6 | element 8 |
| 15 | 8241.759 | 1.156 | air |  |
| 16 | 8.133 | 1.399 | 1.80359 / 40.8 | element 9, asphere |
| 17 | 29.643 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | 29.643 | 0.4 | 1.84666 / 23.8 | element 11 |
| 19 | 5.132 | d19 | air |  |
| 20 | 11.586 | 1.578 | 1.51835 / 70.3 | element 12, asphere |
| 21 | -1903.051 | d21 | air | asphere |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 16 | 0.178419 | -1.74423E-03 | -2.43524E-04 | 8.84289E-05 | -3.13851E-05 | 5.33759E-06 | -4.60617E-07 | 1.56777E-08 |
| 20 | 0 | -7.66562E-04 | 7.82061E-05 | -9.4741E-06 | 1.69202E-07 | 1.30492E-08 | -4.30772E-10 | 0 |
| 21 | 0 | -8.32096E-04 | 9.10521E-05 | -1.41343E-05 | 7.49749E-07 | -2.21508E-08 | 4.12406E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3066 | mm | 0.0172 | printed | TABLE-US-00042 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.87881 | mm | 0.006 | printed | TABLE-US-00042 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.3363 deg, position 1 | 3.48 | mm | 0.0696 | printed | TABLE-US-00042 or the text next to it |
| f_2 | focal length | position 2 | 13.8459 | mm | 0.0554 | printed | TABLE-US-00042 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87324 | mm | 0.00692 | printed | TABLE-US-00042 or the text next to it |
| f_3 | focal length | position 3 | 47.4361 | mm | 0.19 | printed | TABLE-US-00042 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87433 | mm | 0.0237 | printed | TABLE-US-00042 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
