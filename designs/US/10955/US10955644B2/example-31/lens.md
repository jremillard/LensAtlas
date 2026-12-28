# Zoom lens, 21 elements, 149.55 to 388.53 mm, f/4.54 to 4.55

- lens: US10955644B2/example-31
- source: US10955644B2
- example: Example 31, TABLE-US-00033 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 149.55 to 388.53
- f_number: 4.54 to 4.55
- half_field_deg: 4.11 to 1.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system, image pickup optical
system, and image pickup apparatus using the same". It has 21 elements with spherical surfaces only.
The focal length is 149.55 to 388.53 mm at f/4.54 to 4.55, with a half field of 4.11 to 1.57
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 149.55 | 4.54 | 4.105 | 30.45 | 63.94 | 2.5 | 7.44 | 22.22 |
| 2 | 241.57 | 4.55 | 2.535 | 52.79 | 34.45 | 9.64 | 6.02 | 23.64 |
| 3 | 388.53 | 4.55 | 1.575 | 60.62 | 2.5 | 33.76 | 1.79 | 27.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 157.785 | 10.75 | 1.48749 / 70.23 | element 1 |
| 2 | -1520.233 | 8.55 | air |  |
| 3 | 132.43 | 3 | 1.62588 / 35.7 | element 2 |
| 4 | 70.544 | 13.46 | 1.43875 / 94.66 | element 3 |
| 5 | 2517.592 | d5 | air |  |
| 6 | -499.841 | 1.8 | 1.497 / 81.54 | element 4 |
| 7 | 43.071 | 5.19 | 1.84666 / 23.78 | element 5 |
| 8 | 62.906 | 8.83 | air |  |
| 9 | -111.079 | 1.55 | 1.72916 / 54.67 | element 6 |
| 10 | 189.183 | d10 | air |  |
| 11 | 180.743 | 5.64 | 1.497 / 81.54 | element 7 |
| 12 | -165.241 | 1.85 | air |  |
| 13 | 56.446 | 6.41 | 1.497 / 81.54 | element 8 |
| 14 | 284.308 | 12.77 | air |  |
| 15 | 71.737 | 1.5 | 1.881 / 40.14 | element 9 |
| 16 | 33.95 | 8.02 | 1.497 / 81.54 | element 10 |
| 17 | 613.86 | d17 | air |  |
| 18 | infinity | 15.87 | air | stop |
| 19 | 43.309 | 4.98 | 1.59349 / 67 | element 11 |
| 20 | -62.592 | 1.1 | 1.90043 / 37.37 | element 12 |
| 21 | -292.344 | d21 | air |  |
| 22 | -350.136 | 1 | 1.755 / 52.32 | element 13 |
| 23 | 41.322 | d23 | air |  |
| 24 | -70.029 | 2.34 | 1.84666 / 23.78 | element 14 |
| 25 | -26.817 | 0.8 | 1.497 / 81.54 | element 15 |
| 26 | 42.362 | 3.58 | air |  |
| 27 | -64.498 | 0.8 | 1.85025 / 30.05 | element 16 |
| 28 | 112.207 | 4.19 | air |  |
| 29 | 146.095 | 3.5 | 1.61772 / 49.81 | element 17 |
| 30 | -37.067 | 0.3 | air |  |
| 31 | 50.602 | 4.2 | 1.48749 / 70.23 | element 18 |
| 32 | 1106.912 | 1 | 2.001 / 29.13 | element 19 |
| 33 | 951.737 | 24.44 | air |  |
| 34 | 47.325 | 4.07 | 1.5927 / 35.31 | element 20 |
| 35 | -82.015 | 1.2 | 2.001 / 29.13 | element 21 |
| 36 | 124.049 | 29.09 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 149.55 | mm | 0.598 | printed | TABLE-US-00033 or the text next to it |
| f_2 | focal length | position 2 | 241.57 | mm | 0.966 | printed | TABLE-US-00033 or the text next to it |
| f_3 | focal length | position 3 | 388.53 | mm | 1.55 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
