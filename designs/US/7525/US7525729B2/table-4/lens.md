# Zoom lens, 15 elements, 1 to 9.09 mm, f/1.89 to 2.91

- lens: US7525729B2/table-4
- source: US7525729B2
- example: Table 5, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.09
- f_number: 1.89 to 2.91
- half_field_deg: 31.025 to 3.435
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 15
elements and 3 aspheric surfaces. The focal length is 1 to 9.09 mm at f/1.89 to 2.91, with a half
field of 31.025 to 3.435 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.89 | 31.025 | 0.163 | 3.231 | 1.068 | 0.121 |
| 2 | 4.55 | 2.44 | 6.985 | 2.383 | 1.011 | 0.329 | 0.86 |
| 3 | 9.09 | 2.91 | 3.435 | 3.183 | 0.211 | 0.945 | 0.243 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.80634 | 0.154236 | 1.84666 / 23.8 | element 1 |
| 2 | 4.00084 | 0.620355 | 1.49700 / 81.6 | element 2 |
| 3 | -21.42169 | 0.034275 | air |  |
| 4 | 4.12881 | 0.470523 | 1.88300 / 40.8 | element 3 |
| 5 | 29.05648 | d5 | air |  |
| 6 | 29.05648 | 0.077118 | 1.88300 / 40.8 | element 4 |
| 7 | 1.86982 | 0.308472 | air |  |
| 8 | -2.02268 | 0.077118 | 1.88300 / 40.8 | element 5 |
| 9 | 1.83873 | 0.248372 | 1.94595 / 18.0 | element 6 |
| 10 | infinity | d10 | air |  |
| 11 | infinity | 0.224499 | air | stop |
| 12 | 2.74786 | 0.338531 | 1.58313 / 59.5 | element 7, asphere |
| 13 | -8.23034 | d13 | air |  |
| 14 | 4.43587 | 0.226933 | 1.69350 / 53.2 | element 8, asphere |
| 15 | -148.10278 | 0.085687 | 1.80518 / 25.5 | element 9 |
| 16 | 2.92765 | 0.340279 | 1.62041 / 60.3 | element 10 |
| 17 | -2.92765 | d17 | air |  |
| 18 | 15.54080 | 0.085687 | 1.80420 / 46.5 | element 11 |
| 19 | 1.93642 | 0.268834 | air |  |
| 20 | -3.17313 | 0.085687 | 1.69680 / 55.5 | element 12 |
| 21 | infinity | 0.119961 | air |  |
| 22 | 3.28811 | 0.521678 | 1.76802 / 49.2 | element 13, asphere |
| 23 | -2.43795 | 0.119961 | 1.84666 / 23.8 | element 14 |
| 24 | -4.95573 | 0.171373 | air |  |
| 25 | 5.40931 | 0.271353 | 1.69680 / 55.5 | element 15 |
| 26 | -10.87145 | 1.296543 | air |  |
| 27 | infinity | 0.073691 | 1.51680 / 64.2 | prism, filter or cover glass |
| 28 | infinity | 0.171373 | air |  |
| 29 | infinity | 0.191938 | 1.55232 / 63.4 | prism, filter or cover glass |
| 30 | infinity | 0.171373 | air |  |
| 31 | infinity | 0.085687 | 1.51680 / 64.2 | prism, filter or cover glass |
| 32 | infinity | 0.137 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -1.51972E-02 | -3.311E-03 | 0 | 0 |
| 14 | 0 | -2.00864E-02 | 5.2417E-03 | -6.43987E-03 | 3.92173E-03 |
| 22 | 0 | -1.24986E-02 | 3.15251E-03 | -1.15177E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.00654 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.137 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 4.55 | mm | 0.0182 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.137 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 9.09 | mm | 0.0364 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.137 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The printed angle is the full field; half of it is given here.
