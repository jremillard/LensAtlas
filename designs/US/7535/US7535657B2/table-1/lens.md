# Zoom lens, 14 elements, 14.71 to 69.8725 mm, f/2.8501 to 5.0545

- lens: US7535657B2/table-1
- source: US7535657B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.71 to 69.8725
- f_number: 2.8501 to 5.0545
- half_field_deg: 42.6615 to 10.5638
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens system and imaging device". It has 14
elements and 5 aspheric surfaces. The focal length is 14.71 to 69.8725 mm at f/2.8501 to 5.0545,
with a half field of 42.6615 to 10.5638 degrees. The table gives 3 positions.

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
| 1 | 14.71 | 2.8501 | 42.6615 | 1 | 36.851 | 3.937 | 6.037 | 4.829 | 2 |
| 2 | 32.0597 | 3.7238 | 21.9117 | 21.214 | 13.343 | 4.579 | 5.394 | 7.977 | 9.935 |
| 3 | 69.8725 | 5.0545 | 10.5638 | 43.456 | 1.366 | 2.544 | 7.43 | 15.086 | 21.801 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.358 | 5.185 | 1.5891 / 61.253 | element 1 |
| 2 | 381.552 | d2 | air |  |
| 3 | 160.929 | 1.7 | 1.7725 / 49.600 | element 2 |
| 4 | 17.445 | 6.091 | air |  |
| 5 | 60.914 | 1.7 | 1.7725 / 49.600 | element 3 |
| 6 | 22.708 | 0.2 | 1.5361 / 41.207 | element 4 |
| 7 | 17.943 | 4.984 | air | asphere |
| 8 | 33.443 | 5 | 1.9229 / 20.880 | element 5 |
| 9 | 76.538 | d9 | air |  |
| 10 | 20.244 | 0.2 | 1.5146 / 49.961 | element 6, asphere |
| 11 | 23.005 | 4.555 | 1.6180 / 63.396 | element 7 |
| 12 | -113.994 | 4.441 | air |  |
| 13 | infinity | 3 | air | stop |
| 14 | 28.726 | 1.2 | 1.9037 / 31.319 | element 8 |
| 15 | 10.704 | 5.5 | 1.6230 / 58.122 | element 9 |
| 16 | -52.125 | d16 | air | asphere |
| 17 | -1000.000 | 1 | 1.9037 / 31.319 | element 10 |
| 18 | 32.312 | d18 | air |  |
| 19 | 70.952 | 2.525 | 1.5831 / 59.461 | element 11, asphere |
| 20 | -45.105 | d20 | air | asphere |
| 21 | -13.563 | 1.2 | 1.8350 / 42.984 | element 12 |
| 22 | -55.331 | 1.839 | 1.8467 / 23.785 | element 13 |
| 23 | -32.446 | 1 | air |  |
| 24 | 61.394 | 2.916 | 1.9229 / 20.880 | element 14 |
| 25 | -154.436 | d25 | air |  |
| 26 | infinity | 2.01 | 1.5523 / 63.424 | prism, filter or cover glass |
| 27 | infinity | 2.1 | air |  |
| 28 | infinity | 0.5 | 1.5567 / 58.649 | prism, filter or cover glass |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.1092 | -2.822E-05 | -6.366E-08 | 6.44E-11 | -7.54E-13 |
| 10 | 0 | -2.071E-05 | -2.457E-08 | -3.06E-10 | 2.03E-12 |
| 16 | 0.2549 | 3.84E-06 | -2.542E-08 | -2.74E-09 | 2.67E-11 |
| 19 | 0 | 2.296E-05 | -4.8E-07 | 9.29E-09 | -1.23E-10 |
| 20 | 0 | 6.366E-06 | -6.296E-07 | 1.12E-08 | -1.35E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.71 | mm | 0.0588 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.0893 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 32.0597 | mm | 0.128 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.0216 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 69.8725 | mm | 0.279 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.131 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
