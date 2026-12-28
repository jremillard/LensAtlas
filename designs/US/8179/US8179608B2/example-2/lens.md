# Zoom lens, 13 elements, 6.53 to 62.43 mm, f/3.48 to 5.74

- lens: US8179608B2/example-2
- source: US8179608B2
- example: Numerical Example 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.53 to 62.43
- f_number: 3.48 to 5.74
- half_field_deg: 30.7 to 3.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 4 aspheric surfaces. The focal length is 6.53 to 62.43
mm at f/3.48 to 5.74, with a half field of 30.7 to 3.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d23 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.53 | 3.48 | 30.7 | 0.95 | 11.01 | 14.82 | 2.75 | 8.27 | 8.89 |
| 2 | 22.2 | 4.86 | 9.9 | 8.35 | 3.6 | 3.97 | 13.6 | 4.69 | 12.41 |
| 3 | 62.43 | 5.74 | 3.55 | 15.47 | 1 | 0.35 | 17.23 | 9.43 | 7.68 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.882 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 20.372 | 3.9 | 1.497 / 81.5 | element 2 |
| 3 | 189.124 | 0.1 | air |  |
| 4 | 22.341 | 2.2 | 1.6968 / 55.5 | element 3 |
| 5 | 96.515 | d5 | air |  |
| 6 | 645.267 | 1.05 | 1.84954 / 40.1 | element 4, asphere |
| 7 | 7.173 | 3.85 | air | asphere |
| 8 | -13.133 | 0.6 | 1.804 / 46.6 | element 5 |
| 9 | 413.861 | 0.1 | air |  |
| 10 | 29.085 | 1.8 | 1.94595 / 18 | element 6 |
| 11 | -41.398 | d11 | air |  |
| 12 | infinity | 8.5 | 1.834 / 37.2 |  |
| 13 | infinity | 1 | air |  |
| 14 | -11.521 | 0.6 | 1.48749 / 70.2 | element 7 |
| 15 | -14.85 | d15 | air |  |
| 16 | 9.215 | 2.5 | 1.58313 / 59.4 | element 8, asphere |
| 17 | -29.635 | 1 | air | asphere |
| 18 | infinity | 1 | air | stop |
| 19 | 16.958 | 0.6 | 1.84666 / 23.9 | element 9 |
| 20 | 7.903 | 0.9 | air |  |
| 21 | 20.964 | 1.5 | 1.48749 / 70.2 | element 10 |
| 22 | -100.005 | 0.35 | air |  |
| 23 | infinity | d23 | air |  |
| 24 | -44.306 | 0.7 | 1.48749 / 70.2 | element 11 |
| 25 | 63.018 | d25 | air |  |
| 26 | 16.128 | 2.4 | 1.48749 / 70.2 | element 12 |
| 27 | -26.827 | 0.6 | 1.7725 / 49.6 | element 13 |
| 28 | -46.784 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -10205.5 | -1.30281E-05 | 1.29366E-07 | 0 |
| 7 | -0.191728 | -4.85642E-05 | -8.28741E-07 | 0 |
| 16 | -1.40343 | 7.67948E-05 | 1.3465E-07 | -7.9813E-10 |
| 17 | 3.81603 | 8.57577E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.53 | mm | 0.0261 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.89 | mm | 0.0356 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 22.2 | mm | 0.0888 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.41 | mm | 0.0496 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 62.43 | mm | 0.25 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 7.68 | mm | 0.0312 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
