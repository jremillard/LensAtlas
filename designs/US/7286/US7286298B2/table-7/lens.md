# Zoom lens, 10 elements, 8.12 to 45.87 mm

- lens: US7286298B2/table-7
- source: US7286298B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.12 to 45.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens". It has 10 elements and 4
aspheric surfaces. The focal length is 8.12 to 45.87 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 9, at the distance s9 in the table, as printed in the patent.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d3 | d9 | s9 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 8.12 | 1.471 | 26.364 | 26.064 | 6.312 | 4.165 | 1.03135 |
| 2 | 18.3 | 13.534 | 12.153 | 11.853 | 6.874 | 6.75 | 1.05352 |
| 3 | 45.87 | 21.129 | 2 | 1.7 | 18.019 | 5.994 | 1.03952 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.761 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 18.658 | 4.64 | 1.67003 / 47.3 | element 2 |
| 3 | 143.007 | d3 | air |  |
| 4 | 37.646 | 1 | 1.72916 / 54.7 | element 3 |
| 5 | 8.182 | 4.74 | air | asphere |
| 6 | -30.123 | 0.8 | 1.72916 / 54.7 | element 4 |
| 7 | 34.951 | 0.2 | air |  |
| 8 | 16.838 | 1.92 | 1.84666 / 23.8 | element 5 |
| 9 | 65.177 | d9 | air |  |
| 10 | 12.083 | 2.56 | 1.58913 / 61.2 | element 6 |
| 11 | -83.412 | 0.39 | air |  |
| 12 | 6.976 | 2.36 | 1.62299 / 58.2 | element 7 |
| 13 | -478.343 | 0.62 | 1.71736 / 29.5 | element 8 |
| 14 | 5.948 | 1.23 | air |  |
| 15 | 8.539 | 1 | 1.52500 / 56.0 | element 9, asphere |
| 16 | 8.920 | d16 | air | asphere |
| 17 | 15.527 | 1.76 | 1.63908 / 34.5 | element 10 |
| 18 | 65.783 | d18 | air | asphere |
| 19 | infinity | 1.35 | 1.54880 / 67.0 | prism, filter or cover glass |
| 20 | infinity | 0.6 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.1 | prism, filter or cover glass |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 1.4108E-05 | -6.6234E-08 | 1.4549E-09 | 3.9325E-11 |
| 15 | 0 | -3.8E-04 | -1.6E-05 | -1.4136E-08 | -2E-08 |
| 16 | 0 | 1.6E-05 | -9.0547E-06 | -5.6E-08 | -1.4E-08 |
| 18 | 0 | 2.7046E-05 | -1.1969E-07 | -1.5428E-08 | 2.5171E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.12 | mm | 0.0325 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 18.3 | mm | 0.0732 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 45.87 | mm | 0.183 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The text gives the place of the stop: 0.30 mm forward of the 10th surface.
