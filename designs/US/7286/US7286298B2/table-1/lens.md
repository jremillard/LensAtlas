# Zoom lens, 11 elements, 8.12 to 53.51 mm

- lens: US7286298B2/table-1
- source: US7286298B2
- example: Table 1, TABLE-US-00001 in text.md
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
| 1 | 8.12 | 0.5 | 24.361 | 24.061 | 5.351 | 4.992 | 1.0393 |
| 2 | 20.37 | 14.258 | 10.603 | 10.303 | 8.812 | 6.766 | 1.03372 |
| 3 | 53.51 | 22.661 | 2.2 | 1.9 | 23.67 | 3.673 | 1.0108 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.247 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 18.760 | 4.98 | 1.66672 / 48.3 | element 2 |
| 3 | 260.290 | d3 | air |  |
| 4 | 59.800 | 1 | 1.72916 / 54.7 | element 3 |
| 5 | 7.788 | 4.03 | air |  |
| 6 | -52.375 | 0.05 | 1.50706 / 53.6 | element 4, asphere |
| 7 | -69.979 | 0.8 | 1.72916 / 54.7 | element 5 |
| 8 | 28.667 | 0.2 | air |  |
| 9 | 15.200 | 1.86 | 1.84666 / 23.8 | element 6 |
| 10 | 52.331 | d10 | air |  |
| 11 | 12.757 | 1.59 | 1.72916 / 54.7 | element 7 |
| 12 | 488.822 | 0.49 | air |  |
| 13 | 7.558 | 2.4 | 1.62299 / 58.2 | element 8 |
| 14 | -62.278 | 0.89 | 1.69895 / 30.1 | element 9 |
| 15 | 6.086 | 1.74 | air |  |
| 16 | 13 | 1 | 1.52500 / 56.0 | element 10, asphere |
| 17 | 14.44 | d17 | air | asphere |
| 18 | 12.847 | 2.12 | 1.52500 / 56.0 | element 11, asphere |
| 19 | 112.339 | d19 | air | asphere |
| 20 | infinity | 1.35 | 1.54880 / 67.0 | prism, filter or cover glass |
| 21 | infinity | 0.6 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.1 | prism, filter or cover glass |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.5838E-05 | 1.2695E-06 | -2.9413E-08 | 6.0506E-10 |
| 16 | 0 | -2.6E-04 | -7.2E-06 | -3.8E-07 | 1.2E-08 |
| 17 | 0 | 4.6E-05 | -1.9159E-06 | -9.3718E-09 | -9.6597E-09 |
| 18 | 0 | -1.147E-04 | -1.3649E-06 | 2.291E-08 | -1.6758E-09 |
| 19 | 0 | -1.1417E-04 | -6.2587E-07 | -2.0822E-08 | -8.8249E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.12 | mm | 0.0325 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 20.37 | mm | 0.0815 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 53.51 | mm | 0.214 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The text gives the place of the stop: 0.30 mm forward of the 11th surface.
