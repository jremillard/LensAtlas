# Zoom lens, 16 elements, 14.7 to 83.7453 mm, f/2.853 to 5.3334

- lens: US7535657B2/table-7
- source: US7535657B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.7 to 83.7453
- f_number: 2.853 to 5.3334
- half_field_deg: 42.439 to 8.6818
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens system and imaging device". It has 16
elements and 5 aspheric surfaces. The focal length is 14.7 to 83.7453 mm at f/2.853 to 5.3334, with
a half field of 42.439 to 8.6818 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d22 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.7 | 2.853 | 42.439 | 1 | 33.95 | 2.621 | 7.38 | 2.56 | 1 |
| 2 | 35.087 | 3.81 | 19.754 | 23.94 | 11.434 | 4.514 | 4.516 | 4.355 | 11.035 |
| 3 | 83.7453 | 5.3334 | 8.6818 | 47.327 | 1 | 1.8 | 7.58 | 9.304 | 26.501 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 183.226 | 1.5 | 1.6477 / 33.841 | element 1 |
| 2 | 72.384 | 4 | 1.6230 / 58.122 | element 2 |
| 3 | 172.155 | 0.2 | air |  |
| 4 | 69.943 | 4.092 | 1.7725 / 49.624 | element 3 |
| 5 | 298.241 | d5 | air |  |
| 6 | 95.817 | 0.2 | 1.5361 / 41.207 | element 4, asphere |
| 7 | 69.272 | 1.5 | 1.8830 / 40.805 | element 5 |
| 8 | 15.456 | 7.474 | air |  |
| 9 | -97.927 | 1.3 | 1.7725 / 49.624 | element 6 |
| 10 | 40.837 | 0.63 | air |  |
| 11 | 39.617 | 3.186 | 1.9229 / 20.88 | element 7 |
| 12 | -304.336 | 2.793 | air |  |
| 13 | -25.835 | 1.279 | 1.8350 / 42.984 | element 8 |
| 14 | -34.463 | d14 | air |  |
| 15 | 19.823 | 5 | 1.6180 / 63.396 | element 9, asphere |
| 16 | -42.552 | 5 | air | asphere |
| 17 | infinity | 1.58 | air | stop |
| 18 | 60.961 | 0.9 | 1.9037 / 0.313 | element 10 |
| 19 | 12.616 | 5.5 | 1.6180 / 63.396 | element 11 |
| 20 | -32.237 | d20 | air |  |
| 21 | -323.526 | 1 | 1.8830 / 40.805 | element 12 |
| 22 | 32.230 | d22 | air |  |
| 23 | 64.803 | 3.007 | 1.5831 / 59.461 | element 13, asphere |
| 24 | -30.077 | d24 | air | asphere |
| 25 | -15.089 | 1.1 | 1.8350 / 42.984 | element 14 |
| 26 | -33.111 | 2.904 | air |  |
| 27 | -13.200 | 1.2 | 1.5209 / 64.097 | element 15 |
| 28 | -23.078 | 0.814 | air |  |
| 29 | 200.000 | 2.785 | 1.9229 / 20.88 | element 16 |
| 30 | -52.191 | d30 | air |  |
| 31 | infinity | 2.82 | 1.5168 / 64.198 | prism, filter or cover glass |
| 32 | infinity | 1 | air |  |
| 33 | infinity | 0.5 | 1.5567 / 58.649 | prism, filter or cover glass |
| 34 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.077E-05 | -1.93E-08 | 3.357E-11 | -3.97E-14 |
| 15 | 0.3501 | -2.607E-05 | -9.334E-08 | 9.69E-10 | -6.26E-12 |
| 16 | 0 | 1.816E-05 | -8.468E-08 | 1.16E-09 | -6.83E-12 |
| 23 | 0 | 2.098E-05 | -1.184E-07 | 3.9E-09 | 1.03E-11 |
| 24 | 0.0215 | 8.062E-07 | -1.977E-07 | 3.68E-09 | 1.66E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.7 | mm | 0.0588 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.0406 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 35.087 | mm | 0.14 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.0935 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 83.7453 | mm | 0.335 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.12 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 13, 14, 15, 16, none, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31,
  32, 33, 34.
