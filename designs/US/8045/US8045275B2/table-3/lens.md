# Zoom lens, 11 elements, 12 to 23.19 mm, f/4.1

- lens: US8045275B2/table-3
- source: US8045275B2
- example: TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 12 to 23.19
- f_number: 4.1
- half_field_deg: 50.9 to 31.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and image pickup device
having the same". It has 11 elements and 2 aspheric surfaces. The focal length is 12 to 23.19 mm at
f/4.1, with a half field of 50.9 to 31.55 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d9 | d11 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 12 | 4.1 | 50.9 | infinity | 20.58763 | 3.95531 | 22.24374 |
| 2 | 16.55 | 4.1 | 40.95 | infinity | 9.85571 | 3.95531 | 28.58584 |
| 3 | 23.19 | 4.1 | 31.55 | infinity | 1.74991 | 3.95531 | 37.8417 |
| 4 | not given | not given | not given | 165.30458 | 22.39294 | 2.15 | 22.24374 |
| 5 | not given | not given | not given | 168.3542 | 11.66102 | 2.15 | 28.58584 |
| 6 | not given | not given | not given | 180 | 3.55522 | 2.15 | 37.8417 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.10000 | 2.5 | 1.80470 / 40.95 | element 1 |
| 2 | 15.02500 | 6.6 | air | asphere |
| 3 | 40.84000 | 1.5 | 1.90366 / 31.32 | element 2 |
| 4 | 13.00000 | 5.17 | air |  |
| 5 | -141.40000 | 4.9 | 1.56732 / 42.84 | element 3 |
| 6 | -15.38000 | 1.2 | 1.77250 / 49.62 | element 4 |
| 7 | 90.00000 | 0.81 | air |  |
| 8 | 37.71600 | 4.28 | 1.72825 / 28.32 | element 5 |
| 9 | -48.47000 | d9 | air |  |
| 10 | 52.71000 | 2.17 | 1.74330 / 49.22 | element 6 |
| 11 | -247.80000 | d11 | air |  |
| 12 | infinity | 1.92 | air | stop |
| 13 | 14.27000 | 5 | 1.51823 / 58.96 | element 7 |
| 14 | -27.05000 | 0.92 | 1.77250 / 49.62 | element 8 |
| 15 | 71.38000 | 3.52 | air |  |
| 16 | 22.30000 | 1 | 1.90366 / 31.32 | element 9 |
| 17 | 10.57000 | 6.2 | 1.49700 / 81.61 | element 10 |
| 18 | -15.81400 | 0.67 | air |  |
| 19 | -23.28000 | 1.57 | 1.80470 / 40.95 | element 11, asphere |
| 20 | -125.20000 | d20 | air |  |
| 21 | infinity | 2.79 | 1.51680 / 64.2 | prism, filter or cover glass |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1 | 1.17858E-05 | -4.46786E-09 | -1.01693E-10 | -3.49263E-14 |
| 19 | 1 | -5.89604E-05 | -1.29665E-07 | -2.95353E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.0512 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 16.55 | mm | 0.0662 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.00828 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 23.19 | mm | 0.0928 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.0116 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial image distance from the last surface | position 4, object at 165.30458 mm | 1 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| bf_5 | paraxial image distance from the last surface | position 5, object at 168.3542 mm | 1 | mm | 0.00781 | printed | TABLE-US-00003 or the text next to it |
| bf_6 | paraxial image distance from the last surface | position 6, object at 180 mm | 1 | mm | 0.0108 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, none, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22.
- The printed angle is the full field; half of it is given here.
- The settings for a near object are printed too: focal length, F-number and field are not printed
  for them.
- The table prints 313200 for the Abbe number of element 2. The decimal point is lost: element 9 has
  the same index and 31.32.
