# Zoom lens, 21 elements, 15.45 to 58.2 mm, f/2.9

- lens: US12405456B2/example-5
- source: US12405456B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 58.2
- f_number: 2.9
- half_field_deg: 41.48 to 13.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
21 elements and 3 aspheric surfaces. The focal length is 15.45 to 58.2 mm at f/2.9, with a half
field of 41.48 to 13.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d25 | d30 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.45 | 2.9 | 41.48 | 0.8 | 27.48 | 14.75 | 2.62 | 2.6 |
| 2 | 30 | 2.9 | 24.48 | 12.86 | 15.42 | 4.45 | 1.54 | 13.97 |
| 3 | 58.2 | 2.9 | 13.21 | 25.8 | 2.48 | 0.78 | 5.64 | 13.54 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8741.959 | 1.4 | 2.001 / 29.1 | element 1 |
| 2 | 77.425 | 2.07 | air |  |
| 3 | 132.828 | 5.55 | 1.48749 / 70.2 | element 2 |
| 4 | -278.544 | 0.15 | air |  |
| 5 | 81.695 | 4.36 | 1.72916 / 54.7 | element 3 |
| 6 | 698.842 | 0.15 | air |  |
| 7 | 52.27 | 5.59 | 1.72916 / 54.7 | element 4 |
| 8 | 496.392 | d8 | air |  |
| 9 | 231.928 | 0.9 | 1.804 / 46.6 | element 5 |
| 10 | 19.761 | 4.24 | air |  |
| 11 | -78.088 | 0.8 | 1.59282 / 68.6 | element 6 |
| 12 | 53.314 | 3.2 | air |  |
| 13 | -27.41 | 0.8 | 1.497 / 81.5 | element 7 |
| 14 | 57.444 | 2.55 | air |  |
| 15 | 69.921 | 2.53 | 1.85025 / 30.1 | element 8 |
| 16 | -72.259 | d16 | air |  |
| 17 | infinity | 1 | air | stop |
| 18 | 104.572 | 2.48 | 1.84666 / 23.8 | element 9 |
| 19 | -84.594 | 0.6 | air |  |
| 20 | 55.992 | 1 | 1.90043 / 37.4 | element 10 |
| 21 | 31.491 | 4.61 | 1.497 / 81.5 | element 11 |
| 22 | -70.253 | 3.02 | air |  |
| 23 | -28.727 | 0.05 | 1.59022 / 30.1 | element 12, asphere |
| 24 | -29.778 | 0.8 | 1.80518 / 25.4 | element 13 |
| 25 | -100.17 | d25 | air |  |
| 26 | 18.384 | 6.47 | 1.497 / 81.5 | element 14 |
| 27 | -138.084 | 2.89 | air |  |
| 28 | 35.239 | 2 | 1.854 / 40.4 | element 15, asphere |
| 29 | 12.971 | 8.26 | 1.53775 / 74.7 | element 16 |
| 30 | -46.153 | d30 | air |  |
| 31 | 168.469 | 0.8 | 1.6968 / 55.5 | element 17 |
| 32 | 16.983 | 3.73 | air |  |
| 33 | 31.76 | 0.05 | 1.59022 / 30.1 | element 18, asphere |
| 34 | 29.014 | 3.06 | 1.59551 / 39.2 | element 19 |
| 35 | 123.379 | d35 | air |  |
| 36 | -344.548 | 7.53 | 1.90366 / 31.3 | element 20 |
| 37 | -18.233 | 1.2 | 1.84666 / 23.8 | element 21 |
| 38 | -96.734 | 11.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | 8.09779E-06 | -1.18636E-08 | 6.70206E-11 | 0 |
| 28 | 0 | -2.83986E-05 | -4.36898E-08 | -1.47706E-10 | 0 |
| 33 | 0 | 7.39408E-06 | 5.64098E-08 | 1.50619E-10 | -4.36865E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.9 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 11.9 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 58.2 | mm | 0.233 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 11.9 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
