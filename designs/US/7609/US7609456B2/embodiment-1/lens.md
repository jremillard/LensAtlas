# Zoom lens, 11 elements, 18.5 to 68.02 mm, f/4 to 5.8

- lens: US7609456B2/embodiment-1
- source: US7609456B2
- example: Embodiment 1, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 68.02
- f_number: 4 to 5.8
- half_field_deg: 38.8 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Standard zoom lens system". It has 11 elements and
2 aspheric surfaces. The focal length is 18.5 to 68.02 mm at f/4 to 5.8, with a half field of 38.8
to 11.6 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 4 | 38.8 | 2.5 | 25.38 | 8.02 | 39.452571 |
| 2 | 34.87 | 4.8 | 22 | 19 | 10 | 4.8 | 56.34146 |
| 3 | 68.02 | 5.8 | 11.6 | 45.66 | 2 | 3.13 | 75.019964 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.488 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 55.977 | 6.36 | 1.6968 / 55.5 | element 2 |
| 3 | 678.47 | d3 | air |  |
| 4 | 51.189 | 1.4 | 1.7725 / 49.6 | element 3 |
| 5 | 15.487 | 5.37 | air |  |
| 6 | -256.735 | 1.3 | 1.7725 / 49.6 | element 4 |
| 7 | 17.057 | 2.03 | air |  |
| 8 | 18.51 | 4.68 | 1.84666 / 23.8 | element 5 |
| 9 | 46.571 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop in the patent, stop |
| 11 | 24.526 | 2.58 | 1.48749 / 70.2 | 10 in the patent, element 6 |
| 12 | -76.618 | 2.32 | air | 11 in the patent |
| 13 | 19.014 | 2.8 | 1.48749 / 70.2 | 12 in the patent, element 7 |
| 14 | -44.479 | 1 | 1.744 / 44.8 | 13 in the patent, element 8 |
| 15 | 35.612 | d15 | air | 14 in the patent |
| 16 | -35.677 | 2 | 1.52538 / 56.3 | 15 in the patent, element 9, asphere |
| 17 | -33.862 | 0.91 | air | 16 in the patent, asphere |
| 18 | -27.811 | 5.95 | 1.48749 / 70.2 | 17 in the patent, element 10 |
| 19 | -10.81 | 1.2 | 1.80518 / 25.4 | 18 in the patent, element 11 |
| 20 | -13.633 | d20 | air | 19 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | -9.0398E-06 | 0 | 0 |
| 17 | 0 | 6.4536E-05 | 3.7474E-07 | -1.7095E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.44 | mm | 0.158 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 34.87 | mm | 0.139 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.32 | mm | 0.225 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 68.02 | mm | 0.272 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.97 | mm | 0.3 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
