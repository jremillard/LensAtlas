# Zoom lens, 17 elements, 40.81 to 147 mm, f/2.87 to 2.88

- lens: US9459433B2/example-2
- source: US9459433B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.81 to 147
- f_number: 2.87 to 2.88
- half_field_deg: 15.19 to 4.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and zoom lens apparatus using the
same". It has 17 elements and 5 aspheric surfaces. The focal length is 40.81 to 147 mm at f/2.87 to
2.88, with a half field of 15.19 to 4.14 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 40.81 | 2.87 | 15.19 | 2 | 59.2666 | 2.5 | 14.8029 | 2.99285 |
| 2 | 77.27 | 2.88 | 7.915 | 32.85155 | 28.41505 | 4.17182 | 12.98376 | 3.14018 |
| 3 | 147 | 2.88 | 4.145 | 59.48055 | 1.78605 | 3.17256 | 14.13682 | 2.9864 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.9342 | 2.6 | 1.7552 / 27.51 | element 1 |
| 2 | 89.4468 | 8.14 | 1.53775 / 74.69 | element 2 |
| 3 | -452.3801 | 0.15 | air |  |
| 4 | 105.1859 | 5.38 | 1.43875 / 94.93 | element 3 |
| 5 | 537.9832 | d5 | air |  |
| 6 | -4251.3406 | 3.43 | 1.84666 / 23.78 | element 4 |
| 7 | -100.3661 | 0.15 | air |  |
| 8 | -241.8921 | 1.6 | 1.48749 / 70.23 | element 5 |
| 9 | 31.6758 | 2.74 | 1.84666 / 23.78 | element 6 |
| 10 | 37.29 | 5.72 | air |  |
| 11 | -43.0873 | 1.5 | 1.83481 / 42.71 | element 7 |
| 12 | 1933.9919 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 30.8214 | 6.05 | 1.497 / 81.54 | element 8, asphere |
| 15 | -84.2156 | 4.98 | air | asphere |
| 16 | 74.7979 | 1.5 | 1.8 / 29.84 | element 9 |
| 17 | 26.8987 | 6.79 | 1.53775 / 74.69 | element 10 |
| 18 | -48.7068 | 0.15 | air |  |
| 19 | 1439.8277 | 2.96 | 1.58313 / 59.38 | element 11, asphere |
| 20 | -57.567 | d20 | air | asphere |
| 21 | 388.4895 | 1.72 | 1.92286 / 18.9 | element 12 |
| 22 | -105.4464 | 1.1 | 1.7432 / 49.29 | element 13 |
| 23 | 20.6986 | d23 | air | asphere |
| 24 | -65.14 | 1.2 | 1.61293 / 37 | element 14 |
| 25 | 30.391 | d25 | air |  |
| 26 | 39.2635 | 3.25 | 1.83481 / 42.71 | element 15 |
| 27 | -368.4753 | 0.15 | air |  |
| 28 | 59.0291 | 1.6 | 1.78472 / 25.68 | element 16 |
| 29 | 42.3668 | 2.76 | 1.83481 / 42.71 | element 17 |
| 30 | 300 | 24.7617 | air |  |
| 31 | infinity | 4 | 1.51633 / 64.14 |  |
| 32 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | -1.2015E-06 | 1.3512E-08 | 5.8359E-12 |
| 15 | 0 | 2.0862E-05 | 2.9914E-09 | 1.7848E-11 |
| 19 | 0 | 7.8102E-06 | -3.7124E-08 | -2.8476E-11 |
| 20 | 0 | 4.2836E-06 | -3.2041E-08 | -1.2079E-11 |
| 23 | -0.7549 | 6.2561E-06 | 5.7318E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.81 | mm | 0.163 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 28.2 | mm | 0.113 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.19 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 77.27 | mm | 0.309 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 28.2 | mm | 0.113 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 147 | mm | 0.588 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 28.2 | mm | 0.113 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
