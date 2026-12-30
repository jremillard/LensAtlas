# Zoom lens, 19 elements, 28.8615 to 72.7476 mm, f/2.9003 to 2.912

- lens: US10606044B2/table-4
- source: US10606044B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8615 to 72.7476
- f_number: 2.9003 to 2.912
- half_field_deg: 37.8151 to 16.2527
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens and imaging apparatus". It has 19
elements and 3 aspheric surfaces. The focal length is 28.8615 to 72.7476 mm at f/2.9003 to 2.912,
with a half field of 37.8151 to 16.2527 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8615 | 2.9003 | 37.8151 | 3.4266 | 12.9613 | 8.3455 | 35.3233 |
| 2 | 43.6453 | 2.916 | 26.2524 | 13.8084 | 5.7232 | 3.4872 | 46.5242 |
| 3 | 72.7476 | 2.912 | 16.2527 | 34.878 | 0.5004 | 1.1191 | 57.5264 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 273.7418 | 0.8 | 1.92286 / 20.88 | element 1 |
| 2 | 127.6778 | 4.3414 | 1.61800 / 63.39 | element 2 |
| 3 | 1159.8271 | 0.2 | air |  |
| 4 | 54.6742 | 5.354 | 1.69680 / 55.46 | element 3 |
| 5 | 120.5502 | d5 | air |  |
| 6 | 92.7077 | 0.3 | 1.51460 / 49.96 | element 4, asphere |
| 7 | 68.4825 | 1 | 1.72916 / 54.67 | element 5 |
| 8 | 17.2217 | 6.5362 | air |  |
| 9 | -52.3680 | 0.8 | 1.60562 / 43.71 | element 6 |
| 10 | 20.8717 | 5.5815 | 1.76182 / 26.61 | element 7 |
| 11 | -123.0575 | 6.4748 | air |  |
| 12 | -18.2473 | 0.8 | 1.69680 / 55.46 | element 8 |
| 13 | -29.4806 | 0.2 | 1.51460 / 49.96 | element 9 |
| 14 | -29.4806 | d14 | air | asphere |
| 15 | infinity | 1 | air | stop |
| 16 | 58.9832 | 1 | 1.92286 / 20.88 | element 10 |
| 17 | 36.2082 | 10.3244 | 1.49700 / 81.61 | element 11 |
| 18 | -20.6322 | 0.8 | 1.80420 / 46.50 | element 12 |
| 19 | -41.7816 | 0.2 | air |  |
| 20 | 110.8326 | 2.3985 | 1.92286 / 20.88 | element 13 |
| 21 | -1243.0628 | d21 | air |  |
| 22 | 34.0190 | 10.6864 | 1.59282 / 68.62 | element 14 |
| 23 | -37.3010 | 0.8 | 1.90366 / 31.31 | element 15 |
| 24 | -63.6616 | 1.554 | air |  |
| 25 | 31.0017 | 0.8753 | 1.80420 / 46.50 | element 16 |
| 26 | 15.9071 | 6.1139 | 1.49700 / 81.61 | element 17 |
| 27 | 33.4745 | 5.6357 | air |  |
| 28 | -122.8934 | 0.2 | 1.51460 / 49.96 | element 18, asphere |
| 29 | -72.3046 | 1 | 1.48749 / 70.44 | element 19 |
| 30 | -206.0011 | d30 | air |  |
| 31 | infinity | 2 | 1.51680 / 64.20 | prism, filter or cover glass |
| 32 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 9.2161E-06 | -1.61619E-10 | 2.55874E-11 | -9.47994E-14 | 3.34149E-16 |
| 14 | 0 | -3.6515E-06 | -1.82836E-08 | 7.95403E-11 | -3.10116E-13 | 0 |
| 28 | 0 | -1.91716E-05 | -3.37346E-08 | 9.83411E-11 | -6.77413E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8615 | mm | 0.115 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.0954 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 43.6453 | mm | 0.175 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.0379 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 72.7476 | mm | 0.291 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.0364 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
