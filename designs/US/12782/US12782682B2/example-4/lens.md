# Zoom lens, 13 elements, 16.06 to 27.16 mm, f/2.91

- lens: US12782682B2/example-4
- source: US12782682B2
- example: Example 4, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.06 to 27.16
- f_number: 2.91
- half_field_deg: 51.83 to 38.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Group Corporation from the patent "Zoom lens and imaging apparatus". It has 13
elements and 7 aspheric surfaces. The focal length is 16.06 to 27.16 mm at f/2.91, with a half field
of 51.83 to 38.49 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 | d18 | d21 | d25 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.06 | 2.91 | 51.83 | 13.76 | 12.82 | 2.5 | 2.5 | 19.84 | 0.003599 |
| 2 | 19.39 | 2.91 | 47.69 | 8.36 | 9.46 | 3.5 | 2.54 | 22.15 | -0.01633 |
| 3 | 27.16 | 2.91 | 38.495 | 2.2 | 2.99 | 5.93 | 2.83 | 25.9 | -0.039668 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.138 | 1.6 | 1.77173 / 49.2 | element 1 |
| 2 | 13.94 | 9.88 | air | asphere |
| 3 | 374.875 | 1.3 | 1.49845 / 81.6 | element 2 |
| 4 | 21.434 | 0.3 | air |  |
| 5 | 21.236 | 3.8 | 1.79535 / 28.4 | element 3 |
| 6 | 37.808 | d6 | air |  |
| 7 | 28.558 | 2.27 | 1.59666 / 35.4 | element 4 |
| 8 | 64.334 | d8 | air |  |
| 9 | 6872.869 | 2.36 | 1.77173 / 49.2 | element 5, asphere |
| 10 | 2090.499 | 1.25 | air | asphere |
| 11 | 36.544 | 3.93 | 1.49778 / 65.5 | element 6 |
| 12 | 74.916 | 4.02 | air |  |
| 13 | infinity | 2 | air | stop |
| 14 | 31.292 | 1 | 2.00912 / 29.1 | element 7 |
| 15 | 17.403 | 6.9 | 1.49845 / 81.6 | element 8 |
| 16 | -46.767 | 0.3 | air |  |
| 17 | 43.483 | 6.4 | 1.49856 / 81.6 | element 9, asphere |
| 18 | -21.851 | d18 | air | asphere |
| 19 | -59.152 | 3.22 | 1.95825 / 18 | element 10 |
| 20 | -20.647 | 1 | 1.75453 / 35.3 | element 11 |
| 21 | 20.288 | d21 | air |  |
| 22 | 23.167 | 8.62 | 1.4381 / 95.1 | element 12 |
| 23 | -25.475 | 2.74 | air |  |
| 24 | -118.914 | 1.2 | 1.85639 / 40.1 | element 13, asphere |
| 25 | 56.026 | d25 | air | asphere |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.448159 | -1.86189E-06 | -3.09593E-09 | 2.81578E-12 | 0 | 0 |
| 9 | 0 | 4.97165E-05 | 1.93393E-07 | -2.02695E-10 | -1.58137E-12 | 1.03728E-15 |
| 10 | 0 | 6.77292E-05 | 2.56429E-07 | 1.2621E-10 | 0 | 0 |
| 17 | 0 | -6.98803E-06 | -1.25461E-08 | 5.61959E-11 | 0 | 0 |
| 18 | 0 | 1.03744E-05 | -4.8452E-08 | 3.45004E-10 | -2.45693E-12 | 5.36022E-15 |
| 24 | 0 | -3.8213E-05 | 8.39516E-08 | -3.82431E-12 | 0 | 0 |
| 25 | 0 | -1.31196E-05 | 1.00488E-07 | 2.2614E-10 | -2.54214E-12 | 5.85228E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.06 | mm | 0.0642 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 19.39 | mm | 0.0776 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 27.16 | mm | 0.109 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
