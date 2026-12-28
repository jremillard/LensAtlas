# Zoom lens, 18 elements, 1 to 31.003 mm, f/1.6 to 4.71

- lens: US9746651B2/example-5
- source: US9746651B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 31.003
- f_number: 1.6 to 4.71
- half_field_deg: 31.65 to 1.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system and camera system". It has 18 elements and 5 aspheric surfaces. The focal length is 1 to
31.003 mm at f/1.6 to 4.71, with a half field of 31.65 to 1.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d17 | d25 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.60107 | 31.6538 | 0.0545 | 5.3779 | 1.2829 | 0.2119 | 1.9398 | 0.3929 |
| 2 | 5.568 | 3.60524 | 6.4674 | 3.4792 | 1.9533 | 0.3799 | 1.1148 | 1.8501 | 0.4826 |
| 3 | 31.0028 | 4.70659 | 1.1958 | 5.1538 | 0.2786 | 1.2829 | 0.2119 | 0.3294 | 2.0034 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.1455 | 0.3179 | 1.80518 / 25.5 | element 1 |
| 2 | 8.4153 | 0.0021 | 1.56732 / 42.8 | element 2 |
| 3 | 8.4153 | 1.2581 | 1.437 / 95.1 | element 3 |
| 4 | -59.048 | 0.0424 | air |  |
| 5 | 7.8734 | 0.9394 | 1.497 / 81.6 | element 4 |
| 6 | 42.2818 | 0.0424 | air |  |
| 7 | 5.781 | 0.7776 | 1.59282 / 68.6 | element 5 |
| 8 | 11.8873 | d8 | air |  |
| 9 | 5.6649 | 0.1483 | 2.001 / 29.1 | element 6 |
| 10 | 1.4904 | 0.9465 | air |  |
| 11 | -2.5733 | 0.1271 | 1.85135 / 40.1 | element 7, asphere |
| 12 | 5.7773 | 0.059 | air | asphere |
| 13 | 2.7453 | 0.687 | 1.95906 / 17.5 | element 8 |
| 14 | -3.755 | 0.0021 | 1.56732 / 42.8 | element 9 |
| 15 | -3.755 | 0.106 | 2.00069 / 25.5 | element 10 |
| 16 | 12.3382 | d16 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 7.1836 | 0.6193 | 1.69895 / 30 | element 11 |
| 19 | -5.8932 | 0.623 | air |  |
| 20 | -2.901 | 0.1433 | 2.0196 / 21.5 | element 12, asphere |
| 21 | -11.4596 | 0.0021 | 1.56732 / 42.8 | element 13 |
| 22 | -11.4596 | 0.5592 | 1.497 / 81.6 | element 14 |
| 23 | -4.5839 | 0.0424 | air |  |
| 24 | 3.3646 | 1.3022 | 1.55332 / 71.7 | element 15, asphere |
| 25 | -2.5632 | d25 | air | asphere |
| 26 | 16.2369 | 0.136 | 1.91082 / 35.2 | element 16 |
| 27 | 7.1498 | d27 | air |  |
| 28 | 10.2001 | 0.106 | 2.00069 / 25.5 | element 17 |
| 29 | 1.8686 | d29 | air |  |
| 30 | 2.4288 | 0.508 | 1.8061 / 33.3 | element 18 |
| 31 | -13.9329 | 0.2119 | air |  |
| 32 | infinity | 0.3179 | 1.5168 / 64.2 |  |
| 33 | infinity | 0.8457 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 1.07881E-01 | -8.27841E-02 | 2.3927E-02 |
| 12 | 0 | 1.10158E-01 | -8.06112E-02 | 2.7114E-02 |
| 20 | 0 | 4.83931E-03 | -1.81654E-03 | -2.86284E-04 |
| 24 | 0 | -1.75069E-02 | 8.34652E-04 | 1.24945E-05 |
| 25 | 0 | 1.35858E-02 | -1.84514E-03 | 4.00263E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.6538 deg, position 1 | 0.6537 | mm | 0.0131 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 5.568 | mm | 0.0223 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.4674 deg, position 2 | 0.6537 | mm | 0.0131 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 31.0028 | mm | 0.124 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.1958 deg, position 3 | 0.6537 | mm | 0.0131 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
