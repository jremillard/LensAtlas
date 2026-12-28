# Zoom lens, 23 elements, 48.19 to 192.76 mm, f/3.32 to 3.56

- lens: US12287466B2/example-5
- source: US12287466B2
- example: Example 5, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 48.19 to 192.76
- f_number: 3.32 to 3.56
- half_field_deg: 17.6 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 23
elements with spherical surfaces only. The focal length is 48.19 to 192.76 mm at f/3.32 to 3.56,
with a half field of 17.6 to 4.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 27.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d13 | d21 | d26 |
|---|---|---|---|---|---|---|
| 1 | 48.19 | 3.32 | 17.6 | 0.848 | 7.056 | 65.531 |
| 2 | 192.76 | 3.56 | 4.2 | 35.361 | 35.002 | 3.072 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 322.9958 | 2.1 | 1.48749 / 70.24 | element 1 |
| 2 | 57.9481 | 1.484 | air |  |
| 3 | 57.9395 | 4.077 | 1.84103 / 22.98 | element 2 |
| 4 | 91.8827 | 7.045 | air |  |
| 5 | -172.2489 | 2 | 1.8515 / 40.78 | element 3 |
| 6 | 272.3731 | 0.723 | air |  |
| 7 | 264.7048 | 6.518 | 1.52614 / 79.89 | element 4 |
| 8 | -105.1983 | 10.771 | air |  |
| 9 | 83.3396 | 2.201 | 1.8477 / 22.76 | element 5 |
| 10 | 53.4319 | 9.635 | 1.43875 / 94.66 | element 6 |
| 11 | 2822.6861 | 0.12 | air |  |
| 12 | 70.3074 | 6.545 | 1.68953 / 57.02 | element 7 |
| 13 | 561.4467 | d13 | air |  |
| 14 | 62.7144 | 5.172 | 1.5466 / 46.26 | element 8 |
| 15 | -117.4499 | 1.2 | 1.84998 / 25.5 | element 9 |
| 16 | 39.6591 | 5.707 | air |  |
| 17 | -71.1801 | 1.2 | 1.45372 / 92.13 | element 10 |
| 18 | 89.7825 | 0.144 | air |  |
| 19 | 61.1253 | 5.122 | 1.84587 / 22.71 | element 11 |
| 20 | -101.6433 | 1.211 | 1.80879 / 47.12 | element 12 |
| 21 | -355.6222 | d21 | air |  |
| 22 | -129.3291 | 1.01 | 1.78597 / 49.01 | element 13 |
| 23 | 30.6379 | 4.643 | 1.89891 / 29.61 | element 14 |
| 24 | 440.6266 | 0.294 | air |  |
| 25 | -7685.58 | 1 | 1.9 / 38 | element 15 |
| 26 | 81.4299 | d26 | air |  |
| 27 | infinity | 2 | air | stop |
| 28 | 61.2227 | 2.79 | 1.8072 / 47.28 | element 16 |
| 29 | -310.5734 | 0.12 | air |  |
| 30 | 34.506 | 7.279 | 1.44209 / 94.1 | element 17 |
| 31 | -35.1359 | 1.2 | 1.93599 / 28.16 | element 18 |
| 32 | 148.9861 | 7.276 | air |  |
| 33 | 375.7894 | 3.423 | 1.84667 / 23.79 | element 19 |
| 34 | -45.4772 | 2.954 | air |  |
| 35 | 27.9761 | 4.442 | 1.52326 / 71.53 | element 20 |
| 36 | 295.6705 | 1.242 | 1.95375 / 32.32 | element 21 |
| 37 | 22.1099 | 1.02 | air |  |
| 38 | 30.8662 | 2.064 | 1.71317 / 29.34 | element 22 |
| 39 | 62.6728 | 15.598 | air |  |
| 40 | -23.4438 | 1.201 | 1.59461 / 65.44 | element 23 |
| 41 | -53.6425 | 5 | air |  |
| 42 | infinity | 2 | 1.51633 / 64.14 |  |
| 43 | infinity | 28.121 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 48.19 | mm | 0.193 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 192.76 | mm | 0.771 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
