# Zoom lens, 7 elements, 5 to 19.42 mm, f/2.7 to 5.9

- lens: US8094382B2/table-33
- source: US8094382B2
- example: Table 33, TABLE-US-00033 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 19.42
- f_number: 2.7 to 5.9
- half_field_deg: 39.9 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging device
using the same". It has 7 elements and 6 aspheric surfaces. The focal length is 5 to 19.42 mm at
f/2.7 to 5.9, with a half field of 39.9 to 11.6 degrees. The table gives 3 positions.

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
| 1 | 5 | 2.7 | 39.9 | 14.89 | 3 | 2.977 | 0.588325 |
| 2 | 9.62 | 3.7 | 22.8 | 5.867 | 8.107 | 2.563 | 0.587405 |
| 3 | 19.42 | 5.9 | 11.6 | 0.995 | 17.929 | 1.55 | 0.580789 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.044 | 0.7 | 1.72 / 50.3 | element 1 |
| 2 | 7.065 | 2.571 | air |  |
| 3 | 27.38 | 1 | 1.54358 / 55.7 | element 2, asphere |
| 4 | 12.456 | 0.2 | air | asphere |
| 5 | 9.467 | 1.5 | 1.94594 / 18 | element 3 |
| 6 | 12.991 | d6 | air |  |
| 7 | 4.719 | 1.8 | 1.883 / 40.8 | element 4, stop |
| 8 | -7.863 | 0.6 | 1.76182 / 26.6 | element 5 |
| 9 | 4.741 | 0.55 | air |  |
| 10 | 4.014 | 1.1 | 1.54358 / 55.7 | element 6, asphere |
| 11 | 4.308 | d11 | air | asphere |
| 12 | 43.104 | 1.8 | 1.54358 / 55.7 | element 7, asphere |
| 13 | -11.461 | d13 | air | asphere |
| 14 | infinity | 0.35 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.51 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 55.7 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -7.896E-04 | 2.251E-05 | -3.171E-07 | -1.611E-09 |
| 4 | 0 | -9.238E-04 | 2.759E-05 | -4.95E-07 | 0 |
| 10 | 0 | -3.01E-03 | -3.94E-04 | -6.527E-05 | 2.043E-08 |
| 11 | 0 | 1.504E-03 | -9.286E-05 | -1.479E-04 | 1.371E-05 |
| 12 | 0 | 5.87E-04 | -2.874E-05 | 6.167E-07 | 0 |
| 13 | 0 | 1.085E-03 | -4.917E-05 | 9.812E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00033 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00033 or the text next to it |
| f_2 | focal length | position 2 | 9.62 | mm | 0.0385 | printed | TABLE-US-00033 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | TABLE-US-00033 or the text next to it |
| f_3 | focal length | position 3 | 19.42 | mm | 0.0777 | printed | TABLE-US-00033 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.00971 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, stop.
