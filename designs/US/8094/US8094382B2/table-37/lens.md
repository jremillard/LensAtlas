# Zoom lens, 7 elements, 5 to 19.42 mm, f/2.7 to 6

- lens: US8094382B2/table-37
- source: US8094382B2
- example: Table 37, TABLE-US-00037 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 19.42
- f_number: 2.7 to 6
- half_field_deg: 39.9 to 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging device
using the same". It has 7 elements and 8 aspheric surfaces. The focal length is 5 to 19.42 mm at
f/2.7 to 6, with a half field of 39.9 to 11.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5 | 2.7 | 39.9 | 14.875 | 2.871 | 3.292 | 0.591774 |
| 2 | 9.62 | 3.7 | 22.9 | 5.733 | 8.024 | 2.952 | 0.593205 |
| 3 | 19.42 | 6 | 11.5 | 0.992 | 18.706 | 1.413 | 0.599242 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.028 | 0.7 | 1.713 / 53.9 | element 1 |
| 2 | 6.443 | 1.769 | air |  |
| 3 | 11.672 | 0.9 | 1.54358 / 55.7 | element 2, asphere |
| 4 | 6.159 | 0.486 | air | asphere |
| 5 | 6.721 | 2.2 | 1.60641 / 27.2 | element 3, asphere |
| 6 | 16.211 | d6 | air | asphere |
| 7 | 4.886 | 2 | 1.883 / 40.8 | element 4, stop |
| 8 | -8.499 | 0.5 | 1.76182 / 26.6 | element 5 |
| 9 | 5.019 | 0.711 | air |  |
| 10 | 4.748 | 1.1 | 1.54358 / 55.7 | element 6, asphere |
| 11 | 5.509 | d11 | air | asphere |
| 12 | 17.952 | 1.8 | 1.54358 / 55.7 | element 7, asphere |
| 13 | -36.133 | d13 | air | asphere |
| 14 | infinity | 0.35 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.51 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 55.7 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.745E-04 | 2.216E-05 | -6.238E-07 | 5.114E-09 |
| 4 | 0 | -1.287E-03 | 3.475E-05 | -1.393E-06 | 0 |
| 5 | 0 | -6.656E-04 | 5.393E-06 | -5.194E-07 | 0 |
| 6 | 0 | -2.304E-04 | -6.08E-06 | 0 | 0 |
| 10 | 0 | -2.577E-03 | -3.048E-04 | -4.118E-05 | -1.786E-07 |
| 11 | 0 | 1.295E-03 | -9.968E-05 | -7.221E-05 | 6.361E-06 |
| 12 | 0 | 6.674E-04 | -2.151E-05 | 9.254E-07 | 0 |
| 13 | 0 | 9.647E-04 | -3.374E-05 | 1.151E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00037 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00037 or the text next to it |
| f_2 | focal length | position 2 | 9.62 | mm | 0.0385 | printed | TABLE-US-00037 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | TABLE-US-00037 or the text next to it |
| f_3 | focal length | position 3 | 19.42 | mm | 0.0777 | printed | TABLE-US-00037 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.00971 | printed | TABLE-US-00037 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, stop.
