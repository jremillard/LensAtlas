# Zoom lens, 7 elements, 5 to 19.41 mm, f/2.7 to 6

- lens: US8094382B2/table-25
- source: US8094382B2
- example: Table 25, TABLE-US-00025 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 19.41
- f_number: 2.7 to 6
- half_field_deg: 38.7 to 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging device
using the same". It has 7 elements and 8 aspheric surfaces. The focal length is 5 to 19.41 mm at
f/2.7 to 6, with a half field of 38.7 to 11.5 degrees. The table gives 3 positions.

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
| 1 | 5 | 2.7 | 38.7 | 14.973 | 3.034 | 3.794 | 0.590751 |
| 2 | 9.62 | 3.7 | 22.8 | 5.555 | 7.917 | 3.715 | 0.592306 |
| 3 | 19.41 | 6 | 11.5 | 0.969 | 18.989 | 1.823 | 0.595857 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.618 | 0.7 | 1.618 / 63.4 | element 1 |
| 2 | 5.563 | 1.804 | air |  |
| 3 | 12 | 1 | 1.54358 / 55.7 | element 2, asphere |
| 4 | 8.016 | 0.388 | air | asphere |
| 5 | 7.295 | 2 | 1.60641 / 27.2 | element 3, asphere |
| 6 | 13.624 | d6 | air | asphere |
| 7 | 5.103 | 1.9 | 1.883 / 40.8 | element 4, stop |
| 8 | -10.734 | 0.5 | 1.84666 / 23.8 | element 5 |
| 9 | 15.048 | 0.4 | air |  |
| 10 | 200 | 0.9 | 1.60641 / 27.2 | element 6, asphere |
| 11 | 11.145 | d11 | air | asphere |
| 12 | 49.55 | 1.8 | 1.54358 / 55.7 | element 7, asphere |
| 13 | -15.075 | d13 | air | asphere |
| 14 | infinity | 0.35 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.51 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.948E-03 | -6.276E-05 | 7.502E-07 |
| 4 | 0 | 1.68E-03 | -2.414E-05 | -1.921E-06 |
| 5 | 0 | -7.892E-04 | 4.118E-05 | -1.602E-06 |
| 6 | 0 | -9.165E-04 | 7.586E-06 | 3.065E-07 |
| 10 | 0 | 3.573E-03 | -4.299E-05 | -1.717E-05 |
| 11 | 0 | 7.537E-03 | 2.24E-04 | -5.621E-06 |
| 12 | 0 | -4.639E-05 | -9.596E-06 | -8.985E-07 |
| 13 | 0 | 2.784E-04 | -2.713E-05 | -3.906E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00025 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 9.62 | mm | 0.0385 | printed | TABLE-US-00025 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | TABLE-US-00025 or the text next to it |
| f_3 | focal length | position 3 | 19.41 | mm | 0.0776 | printed | TABLE-US-00025 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.00971 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, stop.
