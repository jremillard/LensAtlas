# Zoom lens, 12 elements, 100 to 350 mm, f/5.8 to 8

- lens: US12372764B2/example-6
- source: US12372764B2
- example: Numerical Example 6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 350
- f_number: 5.8 to 8
- half_field_deg: 12.21 to 3.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 4 aspheric surfaces. The focal length is 100 to 350 mm at f/5.8 to
8, with a half field of 12.21 to 3.54 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d8 | d11 | d15 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 100 | 5.8 | 12.21 | 14.58 | 41.5 | 5 | 10.16 | 25.67 | 22.61 | 29.91 |
| 2 | 181.29 | 7 | 6.81 | 53.93 | 23.09 | 3.36 | 8.52 | 42.03 | 12.33 | 45.52 |
| 3 | 350 | 8 | 3.54 | 97.73 | 2.6 | 1.53 | 1 | 65.93 | 0.9 | 62.89 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.96 | 3.56 | 1.48749 / 70.2 | element 1 |
| 2 | 2970.292 | 0.15 | air |  |
| 3 | 136.612 | 1.9 | 1.6134 / 44.3 | element 2 |
| 4 | 57.926 | 5.8 | 1.497 / 81.5 | element 3 |
| 5 | 1014.952 | d5 | air |  |
| 6 | -98.695 | 1 | 1.804 / 46.5 | element 4 |
| 7 | 32.967 | 2.85 | 2.0509 / 26.9 | element 5 |
| 8 | 83.134 | d8 | air |  |
| 9 | infinity | 0.6 | air | stop |
| 10 | 91.871 | 2.4 | 1.4971 / 81.6 | element 6, asphere |
| 11 | -108.954 | d11 | air | asphere |
| 12 | 87.448 | 3.76 | 1.497 / 81.5 | element 7 |
| 13 | -30.162 | 2.39 | air |  |
| 14 | -19.786 | 2 | 1.6804 / 18.1 | element 8, asphere |
| 15 | -26.414 | d15 | air | asphere |
| 16 | 12798.799 | 2.24 | 1.963 / 24.1 | element 9 |
| 17 | -49.891 | 0.95 | 1.83481 / 42.7 | element 10 |
| 18 | 37.33 | d18 | air |  |
| 19 | 127.306 | 5.9 | 1.48749 / 70.2 | element 11 |
| 20 | -50.154 | d20 | air |  |
| 21 | -52.612 | 1.5 | 1.43875 / 94.7 | element 12 |
| 22 | 102.645 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -1.82591E-05 | -3.28414E-07 | 3.26981E-09 | -3.45786E-11 | 7.88756E-14 |
| 11 | 0 | -7.18371E-06 | -3.69839E-07 | 4.13299E-09 | -4.1112E-11 | 1.06406E-13 |
| 14 | 0 | 6.94676E-05 | -3.36098E-07 | 4.13862E-09 | -3.50812E-11 | 1.18904E-13 |
| 15 | 0 | 5.41469E-05 | -2.50303E-07 | 2.53834E-09 | -2.06649E-11 | 6.7325E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 29.91 | mm | 0.12 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 12.21 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 181.29 | mm | 0.725 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.52 | mm | 0.182 | printed | TABLE-US-00016 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.81 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 350 | mm | 1.4 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.89 | mm | 0.252 | printed | TABLE-US-00016 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.54 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
