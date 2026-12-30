# Zoom lens, 11 elements, 8.12 to 53.51 mm

- lens: US7286298B2/table-5
- source: US7286298B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.12 to 53.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens". It has 11 elements and 5
aspheric surfaces. The focal length is 8.12 to 53.51 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 10, at the distance s10 in the table, as printed in the patent.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d3 | d10 | s10 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 8.12 | 0.5 | 24.551 | 24.251 | 4.422 | 5.91 | 1.03961 |
| 2 | 20.36 | 14.95 | 11.112 | 10.812 | 7.414 | 7.571 | 1.04692 |
| 3 | 53.51 | 22.651 | 2.2 | 1.9 | 22.99 | 4.533 | 1.05057 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.665 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 18.670 | 4.93 | 1.66672 / 48.3 | element 2 |
| 3 | 205.524 | d3 | air |  |
| 4 | 50.117 | 1 | 1.72916 / 54.7 | element 3 |
| 5 | 7.819 | 4.22 | air |  |
| 6 | -39.138 | 0.05 | 1.50706 / 53.6 | element 4, asphere |
| 7 | -58.774 | 0.8 | 1.72916 / 54.7 | element 5 |
| 8 | 32.207 | 0.2 | air |  |
| 9 | 15.708 | 1.85 | 1.84666 / 23.8 | element 6 |
| 10 | 54.754 | d10 | air |  |
| 11 | 12.794 | 1.52 | 1.72916 / 54.7 | element 7 |
| 12 | 224.903 | 0.2 | air |  |
| 13 | 7.454 | 2.37 | 1.62299 / 58.2 | element 8 |
| 14 | -87.546 | 0.86 | 1.69895 / 30.1 | element 9 |
| 15 | 6.145 | 2.18 | air |  |
| 16 | 12.707 | 1.01 | 1.52500 / 56.0 | element 10, asphere |
| 17 | 14.052 | d17 | air | asphere |
| 18 | 14.277 | 1.81 | 1.52500 / 56.0 | element 11, asphere |
| 19 | 255.275 | d19 | air | asphere |
| 20 | infinity | 1.35 | 1.54880 / 67.0 | prism, filter or cover glass |
| 21 | infinity | 0.6 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.1 | prism, filter or cover glass |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.6512E-06 | 1.1771E-06 | -2.4306E-08 | 4.2017E-10 |
| 16 | 0 | -2.6E-04 | -6.4175E-06 | -3.3211E-07 | -3.5479E-11 |
| 17 | 0 | 4.6E-05 | 2.0409E-06 | -2.1868E-07 | -1.4E-08 |
| 18 | 0 | -1.5542E-04 | -2.1955E-06 | -1.895E-08 | -1.2476E-09 |
| 19 | 0 | -1.5762E-04 | -1.5046E-06 | -7.0901E-08 | -2.0136E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.12 | mm | 0.0325 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 20.36 | mm | 0.0814 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 53.51 | mm | 0.214 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The text gives the place of the stop: 0.30 mm forward of the 11th surface.
