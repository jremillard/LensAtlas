# Zoom lens, 7 elements, 5 to 19.41 mm, f/2.7 to 5.8

- lens: US8094382B2/table-45
- source: US8094382B2
- example: Table 45, TABLE-US-00045 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 19.41
- f_number: 2.7 to 5.8
- half_field_deg: 40.1 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging device
using the same". It has 7 elements and 8 aspheric surfaces. The focal length is 5 to 19.41 mm at
f/2.7 to 5.8, with a half field of 40.1 to 11.6 degrees. The table gives 3 positions.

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
| 1 | 5 | 2.7 | 40.1 | 14.821 | 3.911 | 3.023 | 0.589756 |
| 2 | 9.62 | 3.6 | 23 | 5.621 | 8.41 | 3.112 | 0.588682 |
| 3 | 19.41 | 5.8 | 11.6 | 1.072 | 18.818 | 1.8 | 0.587066 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.371 | 0.7 | 1.618 / 63.4 | element 1 |
| 2 | 5.852 | 1.8 | air |  |
| 3 | 12 | 1 | 1.54358 / 55.7 | element 2, asphere |
| 4 | 7.453 | 0.46 | air | asphere |
| 5 | 6.077 | 2 | 1.60641 / 27.2 | element 3, asphere |
| 6 | 8.929 | d6 | air | asphere |
| 7 | 5.359 | 1.9 | 1.883 / 40.8 | element 4, stop |
| 8 | -9.497 | 0.5 | 1.84666 / 23.8 | element 5 |
| 9 | 22.152 | 0.4 | air |  |
| 10 | 200 | 0.9 | 1.60641 / 27.2 | element 6, asphere |
| 11 | 10.633 | d11 | air | asphere |
| 12 | 49.55 | 1.8 | 1.54358 / 55.7 | element 7, asphere |
| 13 | -14.133 | d13 | air | asphere |
| 14 | infinity | 0.35 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.51 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 55.7 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.316E-03 | -3.179E-05 | 3.822E-07 |
| 4 | 0 | 1.163E-03 | 4.664E-06 | -9.154E-07 |
| 5 | 0 | -8.606E-04 | 3.269E-05 | -1.394E-06 |
| 6 | 0 | -9.417E-04 | 6.23E-06 | -4.551E-07 |
| 10 | 0 | 3.269E-03 | -3.587E-05 | -1.852E-05 |
| 11 | 0 | 6.755E-03 | 2.505E-04 | -1.878E-05 |
| 12 | 0 | 5.43E-05 | -1.411E-05 | -6.304E-07 |
| 13 | 0 | 3.553E-04 | -3.169E-05 | -1.58E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00045 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00045 or the text next to it |
| f_2 | focal length | position 2 | 9.62 | mm | 0.0385 | printed | TABLE-US-00045 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | TABLE-US-00045 or the text next to it |
| f_3 | focal length | position 3 | 19.41 | mm | 0.0776 | printed | TABLE-US-00045 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.00971 | printed | TABLE-US-00045 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, stop.
