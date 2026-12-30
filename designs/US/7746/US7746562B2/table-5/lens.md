# Zoom lens, 11 elements, 5.13 to 34.45 mm, f/3.51 to 6

- lens: US7746562B2/table-5
- source: US7746562B2
- example: TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 34.45
- f_number: 3.51 to 6
- half_field_deg: 41.44 to 6.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 8 aspheric surfaces. The focal length is 5.13 to 34.45 mm at f/3.51 to
6, with a half field of 41.44 to 6.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.51 | 41.44 | 0.6 | 8.66 | 17.43 | 1 | 3.41 |
| 2 | 13.16 | 5.61 | 15.885 | 4.99 | 4.28 | 9.72 | 9.53 | 2.59 |
| 3 | 34.45 | 6 | 6.25 | 8.76 | 0.5 | 1.05 | 18.19 | 2.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -48.541 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 16.832 | 1.48 | air |  |
| 3 | infinity | 10 | 1.90366 / 31.32 | prism, filter or cover glass |
| 4 | infinity | 0.2 | air |  |
| 5 | 18.089 | 2.8 | 1.72916 / 54.68 | element 2, asphere |
| 6 | -13.688 | d6 | air | asphere |
| 7 | -15.666 | 0.69 | 1.83481 / 42.71 | element 3, asphere |
| 8 | 10.420 | 0.48 | air | asphere |
| 9 | 22.849 | 1.4 | 1.92286 / 20.88 | element 4 |
| 10 | -26.825 | 0.7 | 1.88300 / 40.76 | element 5 |
| 11 | 28.091 | d11 | air |  |
| 12 | 7.984 | 1.1 | 1.62004 / 36.26 | element 6, asphere |
| 13 | 12.841 | 0.63 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | 8.390 | 4.2 | 1.49700 / 81.54 | element 7, asphere |
| 16 | -12.715 | 0.15 | air | asphere |
| 17 | 20.858 | 3.13 | 1.73310 / 48.90 | element 8 |
| 18 | -11.096 | 0.64 | 2.00330 / 28.27 | element 9 |
| 19 | 45.444 | 2.03 | air |  |
| 20 | 29.628 | 1 | 1.88300 / 40.76 | element 10 |
| 21 | 5.905 | d21 | air |  |
| 22 | 9.485 | 2.6 | 1.49700 / 81.54 | element 11 |
| 23 | -67.288 | d23 | air |  |
| 24 | infinity | 0.5 | 1.54771 / 62.84 | prism, filter or cover glass |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 | prism, filter or cover glass |
| 27 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -3.20227E-05 | -4.41726E-08 | 2.02047E-08 | -7.06606E-10 |
| 6 | 0 | 1.21565E-04 | -1.36822E-07 | 2.04976E-08 | -6.73719E-10 |
| 7 | 0 | 3.17622E-04 | -1.05265E-05 | 2.20291E-07 | -3.54143E-09 |
| 8 | 0 | -5.88966E-05 | -7.49146E-06 | -7.7001E-08 | 0 |
| 12 | 0 | -2.63292E-04 | 1.31949E-05 | -1.72362E-06 | 0 |
| 13 | 0 | 1.00751E-05 | 1.54948E-05 | -1.73639E-06 | 0 |
| 15 | 0 | -2.25513E-04 | 1.09723E-06 | -7.0122E-08 | 1.2122E-09 |
| 16 | 0 | 2.31583E-04 | 1.27253E-06 | -4.58123E-08 | 1.24344E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.37 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.44 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 13.16 | mm | 0.0526 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.37 | mm | 0.0159 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.885 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 34.45 | mm | 0.138 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.37 | mm | 0.024 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.25 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The printed angle is the full field; half of it is given here.
