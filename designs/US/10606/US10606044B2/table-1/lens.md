# Zoom lens, 20 elements, 28.858 to 72.7337 mm, f/2.9232 to 2.923

- lens: US10606044B2/table-1
- source: US10606044B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.858 to 72.7337
- f_number: 2.9232 to 2.923
- half_field_deg: 37.8658 to 16.2477
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens and imaging apparatus". It has 20
elements and 3 aspheric surfaces. The focal length is 28.858 to 72.7337 mm at f/2.9232 to 2.923,
with a half field of 37.8658 to 16.2477 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 28.858 | 2.9232 | 37.8658 | 3.4612 | 12.8313 | 6.6361 | 35.7783 |
| 2 | 43.6467 | 2.9123 | 26.24 | 15.4239 | 6.2213 | 2.6888 | 45.4571 |
| 3 | 72.7337 | 2.923 | 16.2477 | 32.074 | 0.5029 | 0.5 | 57.6298 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 206.25950 | 0.8 | 1.92286 / 20.88 | element 1 |
| 2 | 105.47640 | 4.6224 | 1.61800 / 63.39 | element 2 |
| 3 | 552.16740 | 0.2 | air |  |
| 4 | 52.61360 | 5.7381 | 1.69680 / 55.46 | element 3 |
| 5 | 123.90690 | d5 | air |  |
| 6 | 115.83650 | 0.3 | 1.51460 / 49.96 | element 4, asphere |
| 7 | 72.77880 | 1 | 1.72916 / 54.67 | element 5 |
| 8 | 16.84340 | 6.5483 | air |  |
| 9 | -45.90970 | 0.8 | 1.60562 / 43.71 | element 6 |
| 10 | 21.65710 | 5.5636 | 1.76182 / 26.61 | element 7 |
| 11 | -92.36210 | 5.8395 | air |  |
| 12 | -17.86200 | 0.8 | 1.69680 / 55.46 | element 8 |
| 13 | -28.02270 | 0.2 | 1.51460 / 49.96 | element 9 |
| 14 | -28.02270 | d14 | air | asphere |
| 15 | infinity | 1 | air | stop |
| 16 | 53.23810 | 0.8 | 1.92286 / 20.88 | element 10 |
| 17 | 35.22620 | 10.7982 | 1.49700 / 81.61 | element 11 |
| 18 | -19.68920 | 0.8 | 1.80420 / 46.50 | element 12 |
| 19 | -50.65210 | 0.6915 | air |  |
| 20 | 198.35320 | 2.6654 | 1.92286 / 20.88 | element 13 |
| 21 | -165.94390 | d21 | air |  |
| 22 | 40.15550 | 8.404 | 1.59349 / 67.00 | element 14 |
| 23 | -55.92290 | 0.2 | air |  |
| 24 | -112.46930 | 5.1793 | 1.49700 / 81.61 | element 15 |
| 25 | -31.92030 | 0.8 | 1.90366 / 31.31 | element 16 |
| 26 | -62.31770 | 0.2 | air |  |
| 27 | 30.82620 | 2.1737 | 1.80420 / 46.50 | element 17 |
| 28 | 16.56920 | 5.8698 | 1.49700 / 81.61 | element 18 |
| 29 | 35.13670 | 5.0995 | air |  |
| 30 | -216.67320 | 0.2 | 1.51460 / 49.96 | element 19, asphere |
| 31 | -99.71870 | 1 | 1.48749 / 70.44 | element 20 |
| 32 | -2145.44910 | d32 | air |  |
| 33 | infinity | 2 | 1.51680 / 64.20 | prism, filter or cover glass |
| 34 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.14541E-05 | -5.91316E-09 | 4.63776E-11 | -1.69037E-13 | 5.02394E-16 |
| 14 | 0 | -4.10185E-06 | -1.71684E-08 | 3.67008E-11 | -1.96302E-13 | 0 |
| 30 | 0 | -1.94448E-05 | -1.78252E-08 | -3.07457E-12 | -2.25995E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.858 | mm | 0.115 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.0807 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 43.6467 | mm | 0.175 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.0218 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 72.7337 | mm | 0.291 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.0572 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
