# Zoom lens, 12 elements, 16.48 to 34.36 mm, f/4.11 to 4.1

- lens: US12645059B2/example-2
- source: US12645059B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 34.36
- f_number: 4.11 to 4.1
- half_field_deg: 56.4 to 31.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 12 elements and 6 aspheric surfaces. The focal length is 16.48 to 34.36
mm at f/4.11 to 4.1, with a half field of 56.4 to 31.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 | d18 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 4.11 | 56.4 | 18.66 | 9.75 | 1.97 | 16.92 |
| 2 | 24.34 | 4.11 | 42.2 | 7.05 | 8.05 | 3.3 | 24.25 |
| 3 | 34.36 | 4.1 | 31.8 | 0.1 | 6.19 | 4.91 | 32.71 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.7337 | 1.0624 | 1.83971 / 45 | element 1 |
| 2 | 18.4957 | 3.8661 | air |  |
| 3 | 27.7795 | 1.7498 | 1.80625 / 40.91 | element 2, asphere |
| 4 | 13.0989 | 11.1582 | air | asphere |
| 5 | -36.1401 | 0.6998 | 1.4586 / 90.19 | element 3 |
| 6 | 41.1735 | 0.044 | air |  |
| 7 | 32.1481 | 4.411 | 1.71736 / 29.52 | element 4 |
| 8 | -136.7313 | d8 | air |  |
| 9 | 27.8906 | 2.2498 | 1.89795 / 20.21 | element 5 |
| 10 | 102.2212 | 2.473 | air |  |
| 11 | 28.648 | 0.8001 | 1.99755 / 22.73 | element 6 |
| 12 | 12.0883 | 4.5098 | 1.52048 / 76 | element 7 |
| 13 | -357.2532 | 0.9999 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 18.4859 | 5.4999 | 1.43875 / 94.66 | element 8, asphere |
| 16 | -28.4815 | 0.1 | air | asphere |
| 17 | 22.1654 | 1.0799 | 1.48749 / 70.24 | element 9 |
| 18 | 15.5775 | d18 | air |  |
| 19 | 70.0908 | 0.9 | 1.80682 / 48.36 | element 10 |
| 20 | 12.1336 | 5.9324 | 1.51742 / 52.43 | element 11 |
| 21 | -47.5221 | 6.8559 | air |  |
| 22 | -18.6937 | 0.9998 | 1.7645 / 49.1 | element 12, asphere |
| 23 | -34.8873 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.03908568 | 8.8551726E-06 | -4.0532208E-08 | 1.3746027E-10 | -5.3929845E-13 | 5.7314038E-16 |
| 4 | -1.77920273 | 8.8118018E-05 | -7.2398157E-08 | 5.6229935E-10 | -1.9491933E-12 | -1.6758157E-15 |
| 15 | 0 | -2.1597318E-05 | -8.6133358E-08 | 1.3655419E-09 | -2.6126294E-11 | 1.6113117E-13 |
| 16 | 0 | -7.5771434E-06 | -1.4153489E-07 | 3.1031103E-09 | -4.2922173E-11 | 2.3260708E-13 |
| 22 | 1.6234001 | -3.1627312E-05 | 4.3166744E-07 | -8.454144E-09 | 8.0208311E-11 | -3.9191588E-13 |
| 23 | -7.1317456 | -6.5462222E-05 | 1.8282822E-07 | -3.4666022E-09 | 1.9771862E-11 | -7.9951929E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.92 | mm | 0.0677 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 24.34 | mm | 0.0974 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.25 | mm | 0.097 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 34.36 | mm | 0.137 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 32.71 | mm | 0.131 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
