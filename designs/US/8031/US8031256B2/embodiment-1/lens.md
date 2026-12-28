# Zoom lens, 8 elements, 10.66 to 30.7 mm, f/2.87 to 5.6

- lens: US8031256B2/embodiment-1
- source: US8031256B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.66 to 30.7
- f_number: 2.87 to 5.6
- half_field_deg: 38.37 to 14.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup device". It has 8
elements and 5 aspheric surfaces. The focal length is 10.66 to 30.7 mm at f/2.87 to 5.6, with a half
field of 38.37 to 14.15 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 10.66 | 2.87 | 38.37 | 19.6 | 8.216 | 4.611 | 1.845018 |
| 2 | 17.73 | 3.85 | 24.01 | 9.457 | 17.057 | 3.458 | 1.805575 |
| 3 | 30.7 | 5.6 | 14.15 | 2.6 | 30.49 | 1.941 | 1.815287 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.741 | 1 | 1.883 / 40.8 | element 1 |
| 2 | 11.287 | 4 | air |  |
| 3 | 53.365 | 0.997 | 1.618 / 63.9 | element 2 |
| 4 | 25.235 | 0.9 | air | asphere |
| 5 | 19.4 | 1.75 | 1.923 / 20.9 | element 3 |
| 6 | 39.412 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 10.366 | 3.504 | 1.851 / 40.1 | element 4, asphere |
| 9 | -11.916 | 0.5 | 1.6727 / 32.2 | element 5 |
| 10 | 9.372 | 0.373 | air |  |
| 11 | 7.878 | 1.485 | 2.00069 / 25.5 | element 6 |
| 12 | 4.931 | 2.74 | 1.694 / 53.2 | element 7 |
| 13 | 9.684 | d13 | air | asphere |
| 14 | 26.993 | 3.3 | 1.694 / 53.2 | element 8, asphere |
| 15 | -50.286 | d15 | air | asphere |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -4.36401E-05 | -3.25193E-08 | -1.24322E-09 | -1.28479E-11 |
| 8 | 0 | -5.83542E-05 | -9.72397E-07 | -9.85293E-09 | -3.82243E-11 |
| 13 | 0 | 3.98093E-04 | 1.10969E-06 | 2.44889E-07 | -1.48418E-08 |
| 14 | 0 | 8.38274E-05 | -1.06067E-06 | 8.5596E-09 | -2.8655E-11 |
| 15 | 0 | 1.87976E-04 | -2.66297E-06 | 2.04079E-08 | -7.03426E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.66 | mm | 0.0426 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 17.73 | mm | 0.0709 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 30.7 | mm | 0.123 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
