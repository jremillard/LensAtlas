# Zoom lens, 8 elements, 18.5 to 53.5 mm, f/3.59 to 5.75

- lens: US7800835B2/embodiment-1
- source: US7800835B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.5
- f_number: 3.59 to 5.75
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup device". It has 8
elements and 3 aspheric surfaces. The focal length is 18.5 to 53.5 mm at f/3.59 to 5.75. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 |
|---|---|---|---|---|---|
| 1 | 18.5 | 3.59 | not given | 42.32 | 38.502986 |
| 2 | 31.52 | 4.59 | not given | 17.6311 | 52.765007 |
| 3 | 53.5 | 5.75 | not given | 3.218733 | 76.841795 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.2208 | 1.7 | 1.7725 / 49.6 | element 1 |
| 2 | 18.3028 | 0.5748 | air |  |
| 3 | 18.5265 | 2.2 | 1.529962 / 55.8 | element 2, asphere |
| 4 | 12.1167 | 9.8036 | air | asphere |
| 5 | 24.2439 | 3.3268 | 1.846663 / 23.7 | element 3 |
| 6 | 35.4625 | d6 | air |  |
| 7 | infinity | 1.5 | air |  |
| 8 | 18.5569 | 4.384 | 1.51823 / 58.9 | element 4 |
| 9 | -508.1872 | 3 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 26.227 | 4.5698 | 1.496997 / 81.6 | element 5 |
| 12 | -22.9507 | 1 | 1.834001 / 37.3 | element 6 |
| 13 | 37.4662 | 1.7579 | air |  |
| 14 | -133.1549 | 1.4617 | 1.529962 / 55.8 | element 7 |
| 15 | -67.0595 | 2.6193 | air | asphere |
| 16 | -28.1119 | 2.0388 | 1.487489 / 70.4 | element 8 |
| 17 | -15.9169 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.4217E-05 | -3.1163E-07 | 1.2238E-09 | -2.1322E-12 |
| 4 | -0.8204 | 5.141E-05 | -4.4479E-07 | 1.9674E-09 | -4.0118E-12 |
| 15 | 0 | 6.0513E-05 | 1.7083E-07 | -5.7691E-10 | 1.0419E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 31.52 | mm | 0.126 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 53.5 | mm | 0.214 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
