# Zoom lens, 11 elements, 4.719 to 83.398 mm, f/2.92 to 5.25

- lens: US8212913B2/table-23
- source: US8212913B2
- example: Table 23, TABLE-US-00023 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.719 to 83.398
- f_number: 2.92 to 5.25
- half_field_deg: 38.77 to 2.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 3 aspheric surfaces. The focal length is 4.719 to 83.398 mm at f/2.92 to
5.25, with a half field of 38.77 to 2.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7193 | 2.91879 | 38.7672 | 0.6 | 29.9112 | 6.5299 | 5.5994 | 0.880764 |
| 2 | 33.0029 | 3.39129 | 6.3037 | 24.8701 | 3.5832 | 4.6973 | 11.898 | 0.871296 |
| 3 | 83.3978 | 5.24705 | 2.4484 | 29.9169 | 2.4032 | 24.8633 | 3.0057 | 0.849736 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.02764 | 0.3 | 1.84666 / 23.8 | element 1 |
| 2 | 30.28906 | 4.3495 | 1.497 / 81.6 | element 2 |
| 3 | 926.55115 | 0.15 | air |  |
| 4 | 27.23869 | 2.932 | 1.75057 / 48.8 | element 3 |
| 5 | 60.38189 | d5 | air |  |
| 6 | 31.30607 | 0.7 | 2.08 / 30.4 | element 4 |
| 7 | 7.50435 | 4.4651 | air | asphere |
| 8 | -19.17689 | 0.3005 | 1.6894 / 40.4 | element 5 |
| 9 | 17.63798 | 0.7407 | air |  |
| 10 | 17.62356 | 1.6377 | 1.94595 / 18 | element 6 |
| 11 | -93.47757 | d11 | air |  |
| 12 | infinity | 1.2 | air | stop |
| 13 | 8.63828 | 2.201 | 1.6921 / 55.6 | element 7 |
| 14 | 169.54109 | 2.1055 | air |  |
| 15 | 10.35891 | 1.8904 | 1.66924 / 56.9 | element 8, asphere |
| 16 | -8.02287 | 0.3885 | 1.73281 / 34.1 | element 9 |
| 17 | 6.70746 | d17 | air |  |
| 18 | 13.99824 | 2.5 | 1.5882 / 59 | element 10, asphere |
| 19 | -15.33828 | 0.3 | 1.847 / 23.8 | element 11 |
| 20 | -31.91402 | d20 | air |  |
| 21 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -2.51875E-05 | -1.14035E-06 | 2.47341E-08 | -5.29502E-10 |
| 15 | 0 | -3.0212E-04 | -3.20089E-06 | -2.99024E-07 | 5.70906E-09 |
| 18 | 0 | -2.32652E-05 | 1.21758E-06 | -1.61391E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7193 | mm | 0.0189 | printed | TABLE-US-00023 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88094 | mm | 0.006 | printed | TABLE-US-00023 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.7672 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00023 or the text next to it |
| f_2 | focal length | position 2 | 33.0029 | mm | 0.132 | printed | TABLE-US-00023 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87175 | mm | 0.0165 | printed | TABLE-US-00023 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.3037 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00023 or the text next to it |
| f_3 | focal length | position 3 | 83.3978 | mm | 0.334 | printed | TABLE-US-00023 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.85191 | mm | 0.0417 | printed | TABLE-US-00023 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.4484 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
