# Zoom lens, 8 elements, 4.85 to 14.07 mm, f/2.87 to 4.88

- lens: US7342727B2/table-4
- source: US7342727B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.85 to 14.07
- f_number: 2.87 to 4.88
- half_field_deg: 38.33 to 14.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image capture apparatus". It has 8
elements and 6 aspheric surfaces. The focal length is 4.85 to 14.07 mm at f/2.87 to 4.88, with a
half field of 38.33 to 14.26 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.85 | 2.87 | 38.33 | 3.346 | 20.044 | 5.317 | 2.583 | 1.01377 |
| 2 | 9.22 | 3.77 | 21.51 | 4.297 | 7.578 | 12.904 | 1.944 | 1.01187 |
| 3 | 14.07 | 4.88 | 14.26 | 6.3 | 2.399 | 21.974 | 1.02 | 1.01376 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.727 | 0.9 | 1.69700 / 48.514 | element 1 |
| 2 | 11.249 | d2 | air |  |
| 3 | 928.175 | 1.2 | 1.77377 / 47.200 | element 2, asphere |
| 4 | 7.066 | 2.34 | air | asphere |
| 5 | 14.852 | 2.8 | 1.84666 / 23.785 | element 3 |
| 6 | 90.822 | d6 | air |  |
| 7 | infinity | 0.15 | air | stop |
| 8 | 8.544 | 3.099 | 1.58313 / 59.461 | element 4, asphere |
| 9 | -26.882 | 1.2 | air | asphere |
| 10 | 37.037 | 2.582 | 1.48749 / 70.441 | element 5 |
| 11 | -7.508 | 0.8 | 1.59270 / 35.446 | element 6 |
| 12 | 7.062 | 1.39 | air |  |
| 13 | 14.365 | 2.15 | 1.48749 / 70.441 | element 7 |
| 14 | -14.873 | d14 | air |  |
| 15 | 13.196 | 1.6 | 1.77377 / 47.200 | element 8, asphere |
| 16 | 18.772 | d16 | air | asphere |
| 17 | infinity | 1.2 | 1.51680 / 64.198 | prism, filter or cover glass |
| 18 | infinity | 0.6 | air |  |
| 19 | infinity | 0.5 | 1.51680 / 64.198 | prism, filter or cover glass |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.25315E-04 | -1.03693E-05 | 3.14652E-07 | -4.22134E-09 |
| 4 | 0 | -1.55651E-04 | -1.80738E-05 | 6.02111E-07 | -1.34672E-08 |
| 8 | 0 | -3.10648E-04 | 1.88975E-05 | -2.5384E-06 | 9.30777E-08 |
| 9 | 0 | -1.07862E-04 | 2.53124E-05 | -3.50177E-06 | 1.41052E-07 |
| 15 | 0 | 3.38739E-04 | -1.94395E-05 | -1.93926E-07 | -2.29068E-08 |
| 16 | 0 | 6.91896E-04 | -9.04513E-06 | -1.83272E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.85 | mm | 0.0194 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 9.22 | mm | 0.0369 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 14.07 | mm | 0.0563 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
