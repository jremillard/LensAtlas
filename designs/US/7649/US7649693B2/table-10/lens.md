# Zoom lens, 14 elements, 20 to 88 mm, f/2.89 to 4.66

- lens: US7649693B2/table-10
- source: US7649693B2
- example: Table 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20 to 88
- f_number: 2.89 to 4.66
- half_field_deg: 33.14 to 8.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pick-up apparatus". It has 14
elements and 6 aspheric surfaces. The focal length is 20 to 88 mm at f/2.89 to 4.66, with a half
field of 33.14 to 8.49 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d9 | d16 | d18 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 20 | 2.89 | 33.14 | 3.447 | 38 | 4.372 | 3.181 | 7.887 | 2 |
| 2 | 41.95 | 3.52 | 17.1 | 24.779 | 15.015 | 4.221 | 3.332 | 10.468 | 8.255 |
| 3 | 88 | 4.66 | 8.49 | 43 | 1 | 2 | 5.553 | 18.215 | 16.076 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.370 | 9 | 1.6180 / 63.396 | element 1 |
| 2 | 260.955 | d2 | air |  |
| 3 | 133.403 | 2 | 1.8350 / 42.984 | element 2, asphere |
| 4 | 17.570 | 6.501 | air |  |
| 5 | 472.303 | 1.7 | 1.8350 / 42.984 | element 3 |
| 6 | 45.831 | 0.2 | 1.5361 / 41.207 | element 4 |
| 7 | 34.599 | 3.013 | air | asphere |
| 8 | 49.990 | 4.185 | 1.9229 / 20.880 | element 5 |
| 9 | 5000.000 | d9 | air |  |
| 10 | 19.172 | 0.2 | 1.5146 / 49.961 | element 6, asphere |
| 11 | 19.221 | 4.635 | 1.4875 / 70.441 | element 7 |
| 12 | -300.000 | 5 | air |  |
| 13 | infinity | 3.25 | air | stop |
| 14 | 20.595 | 0.9 | 1.9037 / 31.312 | element 8 |
| 15 | 11.395 | 4.368 | 1.6230 / 58.122 | element 9 |
| 16 | -60.206 | d16 | air | asphere |
| 17 | -167.453 | 1 | 1.9037 / 31.319 | element 10 |
| 18 | 24.684 | d18 | air |  |
| 19 | 50.507 | 2.4 | 1.5831 / 59.461 | element 11, asphere |
| 20 | -51.079 | d20 | air | asphere |
| 21 | -13.347 | 1.8 | 1.8830 / 40.805 | element 12 |
| 22 | -5000.000 | 3.275 | 1.8467 / 23.785 | element 13 |
| 23 | -36.845 | 1 | air |  |
| 24 | 45.259 | 3.088 | 1.9229 / 20.880 | element 14 |
| 25 | -500.000 | d25 | air |  |
| 26 | infinity | 2.01 | 1.5523 / 63.424 | prism, filter or cover glass |
| 27 | infinity | 2.1 | air |  |
| 28 | infinity | 0.5 | 1.5567 / 58.649 | prism, filter or cover glass |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -7.08E-08 | -1.98E-10 | -3.45E-12 | -1.17E-15 |
| 7 | -0.1092 | -1.09E-05 | -4.7E-08 | 1.86E-10 | -8.7E-13 |
| 10 | 0 | -1.41E-05 | -2.15E-08 | -1.68E-10 | 7.12E-13 |
| 16 | 0.2549 | 2.68E-05 | -1.25E-07 | 7.04E-10 | -5.36E-12 |
| 19 | 0 | 7.99E-05 | 2.45E-07 | -1.77E-10 | 5.78E-11 |
| 20 | 0 | 4.9E-05 | 3.26E-07 | -8.57E-10 | 7.3256E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20 | mm | 0.08 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.0271 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 41.95 | mm | 0.168 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.0639 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 88 | mm | 0.352 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.0619 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
