# Zoom lens, 6 elements, 4.514 to 21.063 mm, f/2.92 to 6.12

- lens: US8004772B2/table-32
- source: US8004772B2
- example: Table 32, TABLE-US-00032 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.514 to 21.063
- f_number: 2.92 to 6.12
- half_field_deg: 42.97 to 10.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 6 aspheric surfaces. The focal length is 4.514 to 21.063 mm at f/2.92 to 6.12,
with a half field of 42.97 to 10.18 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.5138 | 2.92234 | 42.966 | 14.3758 | 2.4307 | 3.9617 | 0.896327 |
| 2 | 11.0107 | 4.74573 | 19.1684 | 4.2462 | 11.1258 | 2.133 | 0.863446 |
| 3 | 21.063 | 6.11588 | 10.1843 | 0.2 | 20.7413 | 1.8547 | 0.871631 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.2 | 1.06 | 1.8528 / 39 | element 1, asphere |
| 2 | 5.406 | 1.504 | air | asphere |
| 3 | 8.597 | 1.75 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 14.381 | d4 | air |  |
| 5 | 4.378 | 2.5 | 1.80359 / 40.8 | element 3, asphere |
| 6 | -74.886 | 0 | air |  |
| 7 | -74.886 | 0.4 | 1.80518 / 25.5 | element 4 |
| 8 | 3.798 | 0.477 | air |  |
| 9 | 12.732 | 1.144 | 1.7725 / 49.6 | element 5 |
| 10 | -16.773 | 0.3 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 147.88 | 1.334 | 1.60602 / 57.4 | element 6, asphere |
| 13 | -13.664 | d13 | air | asphere |
| 14 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.27932E-07 | -4.95347E-08 | 0 | 0 | 0 | 0 |
| 2 | -1.15549 | 9.45387E-04 | 1.00448E-05 | -3.40038E-06 | 2.83776E-07 | -9.69584E-09 | 1.1752E-10 |
| 3 | 0 | 2.60379E-04 | 6.6778E-06 | -2.20806E-06 | 1.70845E-07 | -5.50808E-09 | 6.38203E-11 |
| 5 | -0.233677 | -3.3727E-04 | 5.87427E-06 | -3.18469E-06 | 2.159E-07 | 0 | 0 |
| 12 | 0 | -3.84815E-04 | 1.89763E-05 | -9.66009E-07 | 2.07197E-07 | -2.90921E-09 | 0 |
| 13 | 0 | -8.25767E-05 | -1.37702E-05 | 1.8248E-06 | 5.4951E-08 | 2.05096E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5138 | mm | 0.0181 | printed | TABLE-US-00032 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.89634 | mm | 0.006 | printed | TABLE-US-00032 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.966 deg, position 1 | 3.8 | mm | 0.076 | printed | TABLE-US-00032 or the text next to it |
| f_2 | focal length | position 2 | 11.0107 | mm | 0.044 | printed | TABLE-US-00032 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.8635 | mm | 0.006 | printed | TABLE-US-00032 or the text next to it |
| f_3 | focal length | position 3 | 21.063 | mm | 0.0843 | printed | TABLE-US-00032 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87175 | mm | 0.0105 | printed | TABLE-US-00032 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `ih_1` (calculated 3.6972): printed image height (constant for all positions)
  is the sensor half diagonal; at the wide-angle limit it does not match the printed half angle
  through the real distortion (positions 2 and 3 do match).
