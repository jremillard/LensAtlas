# Zoom lens, 13 elements, 14.91 to 102.85 mm, f/5 to 6.42

- lens: US9557542B2/example-2
- source: US9557542B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 14.91 to 102.85
- f_number: 5 to 6.42
- half_field_deg: 41.4 to 5.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 5 aspheric surfaces. The focal length is 14.91 to 102.85 mm at f/5 to
6.42, with a half field of 41.4 to 5.97 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 14.91 | 5 | 41.3975 | 0.5 | 27.37 | 2 | 17.47 |
| 2 | 23.85 | 5.77 | 25.6105 | 3.68 | 16.79 | 3.56 | 20.78 |
| 3 | 38.75 | 6 | 15.701 | 11.24 | 9.82 | 6.28 | 19.04 |
| 4 | 62.6 | 6.14 | 9.737 | 18.08 | 4.51 | 7.36 | 18.71 |
| 5 | 102.85 | 6.42 | 5.9705 | 24.32 | 1.5 | 2 | 27.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.008 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 28.779 | 0.1 | air |  |
| 3 | 28.768 | 7.64 | 1.497 / 81.61 | element 2 |
| 4 | 256.188 | 0.1 | air |  |
| 5 | 35.694 | 3.26 | 1.64 / 60.08 | element 3 |
| 6 | 100.342 | d6 | air |  |
| 7 | 128.319 | 0.8 | 1.91082 / 35.25 | element 4 |
| 8 | 11.417 | 5.4 | air |  |
| 9 | 282.386 | 0.9 | 1.85135 / 40.1 | element 5, asphere |
| 10 | 95.936 | 2.71 | 1.94595 / 17.98 | element 6 |
| 11 | -26.56 | 0.8 | 1.864 / 40.58 | element 7 |
| 12 | 64.586 | d12 | air | asphere |
| 13 | infinity | 1 | air | stop |
| 14 | 10.591 | 4.09 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -84.334 | 2.54 | air |  |
| 16 | 19.558 | 1.75 | 1.497 / 81.61 | element 9 |
| 17 | -21.089 | 0.8 | 1.90366 / 31.32 | element 10 |
| 18 | 10.407 | 1.38 | air |  |
| 19 | 13.255 | 2.14 | 1.8061 / 40.92 | element 11 |
| 20 | -42.056 | d20 | air | asphere |
| 21 | -2099.168 | 0.8 | 1.6968 / 55.53 | element 12 |
| 22 | 13.743 | 2 | air |  |
| 23 | 18.865 | 1.62 | 1.52542 / 55.78 | element 13, asphere |
| 24 | 64.303 | d24 | air |  |
| 25 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -1.0953E-04 | -2.91177E-07 | 5.65193E-10 |
| 12 | 0 | -1.29027E-04 | -5.97794E-08 | 1.59623E-09 |
| 14 | -0.399 | -1.13338E-05 | 2.0457E-07 | -3.24281E-09 |
| 20 | 0 | 9.21418E-05 | 4.1841E-07 | 2.17524E-09 |
| 23 | 0 | 2.08035E-05 | -1.68061E-08 | -5.0984E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.91 | mm | 0.0596 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.3975 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 23.85 | mm | 0.0954 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 38.75 | mm | 0.155 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 62.6 | mm | 0.25 | printed | TABLE-US-00002 or the text next to it |
| f_5 | focal length | position 5 | 102.85 | mm | 0.411 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
