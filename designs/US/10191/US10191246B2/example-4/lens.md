# Zoom lens, 16 elements, 32.48 to 61.38 mm, f/4.12

- lens: US10191246B2/example-4
- source: US10191246B2
- example: Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.48 to 61.38
- f_number: 4.12
- half_field_deg: 40.1 to 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 16
elements and 5 aspheric surfaces. The focal length is 32.48 to 61.38 mm at f/4.12, with a half field
of 40.1 to 23.5 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d21 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 32.48 | 4.12 | 40.1 | 0.93 | 13.92 | 2.54 | 0.78 | 0.001197 |
| 2 | 44.65 | 4.12 | 30.9 | 8.19 | 6.69 | 3.93 | 10.2 | 0.010965 |
| 3 | 61.38 | 4.12 | 23.5 | 22.13 | 1.74 | 5.21 | 18.22 | 0.012524 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.5341 | 1.72 | 1.80809 / 22.76 | element 1 |
| 2 | 50.928 | 7.9528 | 1.83481 / 42.72 | element 2 |
| 3 | 165.3252 | d3 | air |  |
| 4 | 103.8469 | 1.35 | 1.90366 / 31.31 | element 3 |
| 5 | 20.8556 | 0.49 | 1.63351 / 23.63 | element 4 |
| 6 | 18.8215 | 11.6449 | air | asphere |
| 7 | -132.1313 | 1.3242 | 1.53775 / 74.7 | element 5 |
| 8 | 31.4734 | 5.6787 | 1.92119 / 23.96 | element 6 |
| 9 | -782.1518 | 8.0123 | air |  |
| 10 | -38.7789 | 1.1991 | 1.6935 / 53.2 | element 7 |
| 11 | -93.0078 | d11 | air |  |
| 12 | 22.296 | 5.9513 | 1.43875 / 94.66 | element 8 |
| 13 | -48.0796 | 1.899 | air |  |
| 14 | infinity | 3.8521 | air | stop |
| 15 | -235.6937 | 1.9499 | 1.6935 / 53.18 | element 9, asphere |
| 16 | 320.7407 | 2.6473 | air | asphere |
| 17 | infinity | 1.2991 | 1.66998 / 39.27 | element 10 |
| 18 | 49.7098 | 3.4493 | air |  |
| 19 | 47.1351 | 1.4091 | 1.54814 / 45.82 | element 11 |
| 20 | 24.6086 | 8.077 | 1.497 / 81.54 | element 12 |
| 21 | -20.7419 | d21 | air |  |
| 22 | 107.1909 | 3.9178 | 1.68893 / 31.16 | element 13, asphere |
| 23 | 45.2777 | 12.482 | air | asphere |
| 24 | -16.8941 | 1.1992 | 1.80518 / 25.46 | element 14 |
| 25 | -24.2338 | d25 | air |  |
| 26 | -75.6856 | 6.5851 | 1.90366 / 31.31 | element 15 |
| 27 | -34.4124 | 1.5191 | 1.60342 / 38.01 | element 16 |
| 28 | -50.3641 | 26.2395 | air |  |
| 29 | infinity | 3.25 | 1.5168 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | -0.35460582 | 8.2750662E-07 | -2.7628065E-06 | 5.9497197E-07 | -5.6619233E-08 | 1.5840542E-09 | -9.529874E-11 | 4.2401502E-11 |
| 15 | -0.02332174 | -3.4782793E-05 | -4.1537029E-06 | 8.5295259E-07 | 2.7888695E-10 | -1.2403035E-08 | 4.0014214E-10 | 1.4793228E-10 |
| 16 | -6 | 3.3854972E-06 | -4.0878035E-06 | 6.6519487E-07 | 1.2864216E-07 | -3.6298908E-08 | 2.1717695E-09 | 1.4678175E-10 |
| 22 | -4.3268958 | 1.7800912E-05 | -1.4430158E-06 | 5.6226588E-08 | 1.3784442E-08 | 3.0768746E-09 | -7.6978364E-10 | -7.267381E-12 |
| 23 | -1.012814093 | 2.4799881E-05 | -2.7038149E-06 | 2.4416181E-07 | 4.6405261E-08 | -1.5401534E-08 | 2.3901995E-09 | -2.0988432E-10 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 6 | -4.7113217E-12 | 2.434126E-13 | -1.3677695E-14 | 1.1167957E-15 | -5.2543704E-17 | 9.1198339E-19 |
| 15 | -1.2754981E-11 | 1.2188827E-12 | -3.997539E-13 | 5.4532462E-14 | -3.1313559E-15 | 6.6246435E-17 |
| 16 | -7.6662866E-12 | -1.6233415E-12 | -8.0225976E-14 | 3.9969179E-14 | -2.9108379E-15 | 6.7292978E-17 |
| 22 | 1.2832766E-11 | -1.1026885E-12 | 1.0480622E-14 | 3.252374E-15 | -1.8409916E-16 | 3.2403356E-18 |
| 23 | 2.1998336E-12 | 2.0503039E-12 | -2.9284393E-13 | 2.1185963E-14 | -8.3430553E-16 | 1.3952332E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.48 | mm | 0.13 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 44.65 | mm | 0.179 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 61.38 | mm | 0.246 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
