# Zoom lens, 16 elements, 14.42 to 33.95 mm, f/4.08 to 4.12

- lens: US12320963B2/example-3
- source: US12320963B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.42 to 33.95
- f_number: 4.08 to 4.12
- half_field_deg: 53.26 to 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 16 elements and 6 aspheric surfaces. The focal length is 14.42 to 33.95 mm at f/4.08
to 4.12, with a half field of 53.26 to 32.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d18 | d23 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.42 | 4.08 | 53.26 | 27.76 | 4.14 | 1.4 | 7.46 | 3.78 |
| 2 | 24.42 | 4.08 | 41.34 | 8 | 2.93 | 2.29 | 6.57 | 17.21 |
| 3 | 33.95 | 4.12 | 32.5 | 2.38 | 1.3 | 1.88 | 6.97 | 32 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.599 | 1.4 | 1.7725 / 49.6 | element 1 |
| 2 | 18.113 | 5.22 | air |  |
| 3 | 22.075 | 2.2 | 1.58313 / 59.4 | element 2, asphere |
| 4 | 10.628 | 10.87 | air | asphere |
| 5 | -44.745 | 1 | 1.497 / 81.5 | element 3 |
| 6 | 57.018 | 0.2 | air |  |
| 7 | 34.464 | 5 | 1.834 / 37.2 | element 4 |
| 8 | -232.206 | d8 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 28.19 | 0.9 | 1.95375 / 32.3 | element 5 |
| 11 | 16.928 | 4.39 | 1.6398 / 34.5 | element 6 |
| 12 | 92.174 | 0.15 | air |  |
| 13 | 22.781 | 0.9 | 1.91082 / 35.3 | element 7 |
| 14 | 13.865 | 7.08 | 1.51633 / 64.1 | element 8 |
| 15 | -77.716 | 1.33 | air |  |
| 16 | -101.166 | 0.7 | 1.72047 / 34.7 | element 9 |
| 17 | 22.54 | 2.37 | 2.00069 / 25.5 | element 10 |
| 18 | 52.661 | d18 | air |  |
| 19 | 27.758 | 0.9 | 1.804 / 46.5 | element 11 |
| 20 | 13.29 | 6.78 | 1.497 / 81.5 | element 12 |
| 21 | -85.129 | 0.2 | air |  |
| 22 | 31.208 | 6.99 | 1.497 / 81.5 | element 13, asphere |
| 23 | -21.124 | d23 | air | asphere |
| 24 | 97.737 | 0.75 | 1.804 / 46.5 | element 14 |
| 25 | 22.02 | d25 | air |  |
| 26 | -83.892 | 1.6 | 1.854 / 40.4 | element 15, asphere |
| 27 | 1997.53 | d27 | air | asphere |
| 28 | -426.907 | 5.12 | 1.48749 / 70.2 | element 16 |
| 29 | -49.575 | 14.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -4.03233E-05 | 2.8431E-07 | -1.85419E-09 | 6.48125E-12 | -1.22378E-14 | 9.28892E-18 |
| 4 | -0.560601 | -6.16452E-05 | 2.38219E-07 | -1.71089E-09 | -6.46493E-12 | 6.50194E-14 | -1.76965E-16 |
| 22 | 0 | -1.67837E-05 | -3.64843E-08 | 1.07618E-09 | -1.2435E-11 | 7.09601E-14 | 0 |
| 23 | 0 | 1.93177E-05 | -1.27575E-07 | 6.12378E-10 | -8.15372E-12 | 4.33482E-14 | 0 |
| 26 | 0 | 2.55101E-05 | -2.64846E-07 | -4.5496E-10 | 8.83199E-12 | -3.33076E-14 | 0 |
| 27 | 0 | 3.69079E-05 | -2.56285E-07 | 4.52183E-10 | 1.4725E-12 | -6.14678E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.42 | mm | 0.0577 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.99 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.26 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 24.42 | mm | 0.0977 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.99 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 33.95 | mm | 0.136 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.99 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih_1` (calculated 17.4942): printed 21.64 is the sensor half diagonal; with
  wide-end distortion the 53.26 deg ray lands near 17.5.
