# Zoom lens, 11 elements, 2.54 to 77.1 mm, f/1.85 to 4.2

- lens: US9291803B2/table-4
- source: US9291803B2
- example: TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.54 to 77.1
- f_number: 1.85 to 4.2
- half_field_deg: 18.965 to 0.835
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 3 aspheric surfaces. The focal length is 2.54 to 77.1 mm
at f/1.85 to 4.2, with a half field of 18.965 to 0.835 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d18 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.54 | 1.85 | 18.965 | 0.72 | 25.92 | 11.61 | 5.1 | 4.77 |
| 2 | 13.61 | 3.26 | 4.695 | 15.48 | 11.17 | 1.7 | 8.31 | 11.48 |
| 3 | 77.1 | 4.2 | 0.835 | 25.31 | 1.33 | 2.28 | 11.46 | 7.75 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.047 | 1.1 | 1.85478 / 24.8 | element 1 |
| 2 | 23.495 | 3.92 | 1.59522 / 67.7 | element 2 |
| 3 | -553.960 | 0.13 | air |  |
| 4 | 25.026 | 2.3 | 1.88300 / 40.8 | element 3 |
| 5 | 87.199 | d5 | air |  |
| 6 | 402.012 | 0.45 | 2.00100 / 29.1 | element 4 |
| 7 | 5.166 | 2.85 | air |  |
| 8 | -9.280 | 0.6 | 1.85135 / 40.1 | element 5 |
| 9 | 34.473 | 0.12 | air | asphere |
| 10 | 23.900 | 1.88 | 1.95906 / 17.5 | element 6 |
| 11 | -15.756 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 18.235 | 1.75 | 1.69350 / 53.2 | element 7, asphere |
| 14 | 811.352 | 0.37 | air | asphere |
| 15 | 11.492 | 4.6 | 1.43875 / 94.9 | element 8 |
| 16 | -10.290 | 0.34 | air |  |
| 17 | 28.318 | 0.6 | 1.91082 / 35.3 | element 9 |
| 18 | 7.835 | d18 | air |  |
| 19 | 11.999 | 4.97 | 1.49700 / 81.5 | element 10 |
| 20 | -11.462 | 0.6 | 1.85478 / 24.8 | element 11 |
| 21 | -20.034 | d21 | air |  |
| 22 | infinity | 1.78 | 1.51633 / 64.1 | prism, filter or cover glass |
| 23 | infinity | 1.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 13.0811 | -2.87533E-04 | 2.81606E-06 | -1.78421E-08 | -4.34438E-09 |
| 13 | 1.1283 | 1.11109E-04 | -1.78002E-06 | -6.37095E-08 | 0 |
| 14 | 22567.5 | 4.2065E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.54 | mm | 0.0102 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.28 | mm | 0.0104 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 13.61 | mm | 0.0544 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.28 | mm | 0.0221 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 77.1 | mm | 0.308 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.28 | mm | 0.0783 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The printed angle is the full field; half of it is given here.
