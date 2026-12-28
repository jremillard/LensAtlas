# Zoom lens, 7 elements, 5 to 19.42 mm, f/2.7 to 5.9

- lens: US8094382B2/table-17
- source: US8094382B2
- example: Table 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 19.42
- f_number: 2.7 to 5.9
- half_field_deg: 38.7 to 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging device
using the same". It has 7 elements and 8 aspheric surfaces. The focal length is 5 to 19.42 mm at
f/2.7 to 5.9, with a half field of 38.7 to 11.5 degrees. The table gives 3 positions.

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
| 1 | 5 | 2.7 | 38.7 | 15.069 | 3.25 | 3.016 | 0.591041 |
| 2 | 9.62 | 3.7 | 22.7 | 5.813 | 8.539 | 2.675 | 0.590025 |
| 3 | 19.42 | 5.9 | 11.5 | 0.816 | 18.882 | 1.811 | 0.589124 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.097 | 0.7 | 1.713 / 53.9 | element 1 |
| 2 | 6.308 | 1.686 | air |  |
| 3 | 11.905 | 0.9 | 1.54358 / 55.7 | element 2, asphere |
| 4 | 6.168 | 0.414 | air | asphere |
| 5 | 6.919 | 2.2 | 1.60641 / 27.2 | element 3, asphere |
| 6 | 21.635 | d6 | air | asphere |
| 7 | 4.823 | 2 | 1.883 / 40.8 | element 4, stop |
| 8 | -7.571 | 0.5 | 1.76182 / 26.6 | element 5 |
| 9 | 4.962 | 0.55 | air |  |
| 10 | 4.472 | 1.1 | 1.54358 / 55.7 | element 6, asphere |
| 11 | 4.612 | d11 | air | asphere |
| 12 | 23.13 | 1.8 | 1.54358 / 55.7 | element 7, asphere |
| 13 | -15.213 | d13 | air | asphere |
| 14 | infinity | 0.35 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.51 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.106E-04 | 2.22E-05 | -6.5E-07 | 2.771E-09 |
| 4 | 0 | -1.331E-03 | 3.417E-05 | -1.472E-06 | 0 |
| 5 | 0 | -7.254E-04 | 4.135E-06 | -3.974E-07 | 0 |
| 6 | 0 | -2.969E-04 | -5.746E-06 | 0 | 0 |
| 10 | 0 | -2.886E-03 | -3.329E-04 | -5.819E-05 | 1.04E-06 |
| 11 | 0 | 1.352E-03 | -1.541E-04 | -8.629E-05 | 8.181E-06 |
| 12 | 0 | 5.95E-04 | -2.604E-05 | 7.132E-07 | 0 |
| 13 | 0 | 1.002E-03 | -4.48E-05 | 1.043E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 9.62 | mm | 0.0385 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 19.42 | mm | 0.0777 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.00971 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, stop.
