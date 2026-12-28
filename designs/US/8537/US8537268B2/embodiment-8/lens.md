# Zoom lens, 10 elements, 5.271 to 12.369 mm, f/2.07 to 2.8

- lens: US8537268B2/embodiment-8
- source: US8537268B2
- example: Embodiment 8, TABLE-US-00023 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.271 to 12.369
- f_number: 2.07 to 2.8
- half_field_deg: 45.54 to 21.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 10 elements and 4 aspheric surfaces. The focal length is 5.271 to 12.369 mm at f/2.07 to 2.8,
with a half field of 45.54 to 21.21 degrees. The table gives 3 positions.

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
| 1 | 5.2709 | 2.07058 | 45.5394 | 21.4345 | 5.9883 | 4.3396 | 3.5408 | 0.880999 |
| 2 | 8.0455 | 2.37355 | 31.6562 | 9.0602 | 4.8062 | 5.3349 | 5.0839 | 0.879407 |
| 3 | 12.3689 | 2.80491 | 21.206 | 1.5 | 3 | 6.7548 | 7.6512 | 0.868375 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.722 | 1.85 | 1.74993 / 45.4 | element 1 |
| 2 | 7.494 | 3.546 | air | asphere |
| 3 | 12.261 | 2.1 | 1.92286 / 20.9 | element 2 |
| 4 | 17.262 | d4 | air |  |
| 5 | 13.879 | 2.2 | 1.80359 / 40.8 | element 3, asphere |
| 6 | -25.952 | 0.005 | 1.56732 / 42.8 | element 4 |
| 7 | -25.952 | 0.57 | 1.8061 / 33.3 | element 5 |
| 8 | 19.006 | d8 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 9.985 | 2.65 | 1.68863 / 52.8 | element 6, asphere |
| 11 | -75.404 | 0.784 | air |  |
| 12 | 10.972 | 1.621 | 1.83481 / 42.7 | element 7 |
| 13 | -15.553 | 0.005 | 1.56732 / 42.8 | element 8 |
| 14 | -15.553 | 0.405 | 1.72825 / 28.3 | element 9 |
| 15 | 5.717 | d15 | air |  |
| 16 | 12.483 | 2.024 | 1.60602 / 57.4 | element 10 |
| 17 | 178.731 | d17 | air | asphere |
| 18 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -2.53987 | 6.02864E-04 | -4.74973E-06 | 5.1342E-08 | -2.16011E-10 | 2.55461E-29 |
| 5 | 4.23399 | -2.05015E-04 | -6.25457E-06 | 1.54072E-07 | -7.2702E-09 | 0 |
| 10 | -0.0388628 | -2.24844E-04 | 7.45501E-06 | -7.339E-07 | 2.23128E-08 | 0 |
| 17 | 0 | 2.15833E-05 | 1.28143E-05 | -1.52561E-06 | 7.60102E-08 | -1.4695E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2709 | mm | 0.0211 | printed | TABLE-US-00023 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.881 | mm | 0.006 | printed | TABLE-US-00023 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.5394 deg, position 1 | 4.625 | mm | 0.0925 | printed | TABLE-US-00023 or the text next to it |
| f_2 | focal length | position 2 | 8.0455 | mm | 0.0322 | printed | TABLE-US-00023 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87941 | mm | 0.006 | printed | TABLE-US-00023 or the text next to it |
| f_3 | focal length | position 3 | 12.3689 | mm | 0.0495 | printed | TABLE-US-00023 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.86838 | mm | 0.00618 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
