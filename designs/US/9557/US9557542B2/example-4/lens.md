# Zoom lens, 12 elements, 14.63 to 100.97 mm, f/4.55 to 6.42

- lens: US9557542B2/example-4
- source: US9557542B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 14.63 to 100.97
- f_number: 4.55 to 6.42
- half_field_deg: 41.84 to 6.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 6 aspheric surfaces. The focal length is 14.63 to 100.97 mm at f/4.55
to 6.42, with a half field of 41.84 to 6.11 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 14.63 | 4.55 | 41.836 | 0.5 | 24.55 | 2 | 22.35 |
| 2 | 23.41 | 5.44 | 26.088 | 1.46 | 13.76 | 5.56 | 24.3 |
| 3 | 38.05 | 5.36 | 15.913 | 11.32 | 7.68 | 11.5 | 16.66 |
| 4 | 61.46 | 5.52 | 9.912 | 18.9 | 3.98 | 12.38 | 16.8 |
| 5 | 100.97 | 6.42 | 6.1085 | 23.56 | 1.52 | 7.04 | 29.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64 | 1.2 | 2.00069 / 25.46 | element 1 |
| 2 | 34.022 | 0.3 | air |  |
| 3 | 35.477 | 3.76 | 1.72916 / 54.68 | element 2 |
| 4 | 149.743 | 0.1 | air |  |
| 5 | 28.699 | 3.64 | 1.72916 / 54.68 | element 3 |
| 6 | 97.637 | d6 | air |  |
| 7 | 41.795 | 0.9 | 2.0033 / 28.27 | element 4 |
| 8 | 10.247 | 5.26 | air |  |
| 9 | -22.715 | 0.8 | 1.85135 / 40.1 | element 5, asphere |
| 10 | 198.558 | 0.11 | air | asphere |
| 11 | 31.9 | 2.83 | 1.94595 / 17.98 | element 6 |
| 12 | -27.035 | 0.6 | air |  |
| 13 | -19.811 | 0.8 | 1.883 / 40.76 | element 7 |
| 14 | -128.044 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 10.46 | 2.6 | 1.58313 / 59.38 | element 8, asphere |
| 17 | -37.577 | 2.27 | air | asphere |
| 18 | 48.553 | 0.8 | 1.91082 / 35.25 | element 9 |
| 19 | 7.732 | 3.82 | 1.497 / 81.61 | element 10 |
| 20 | -18.209 | d20 | air |  |
| 21 | -59.599 | 0.8 | 1.497 / 81.61 | element 11 |
| 22 | 12.676 | 1.3 | air |  |
| 23 | 18.368 | 1.8 | 1.52542 / 55.78 | element 12, asphere |
| 24 | 58.363 | d24 | air | asphere |
| 25 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.47793E-04 | 1.08021E-06 | 7.44511E-09 | -8.50234E-11 |
| 10 | 0 | -1.39618E-04 | 1.47173E-06 | 2.74729E-09 | -5.56801E-11 |
| 16 | -0.234 | -4.3904E-05 | 1.99715E-07 | 1.3706E-09 | 0 |
| 17 | 0 | 8.90177E-05 | 4.69065E-08 | 0 | 0 |
| 23 | 0 | 4.7684E-05 | 1.55434E-07 | 2.90532E-09 | 0 |
| 24 | 0 | 2E-05 | -2E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.63 | mm | 0.0585 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.836 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 23.41 | mm | 0.0936 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 38.05 | mm | 0.152 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 61.46 | mm | 0.246 | printed | TABLE-US-00004 or the text next to it |
| f_5 | focal length | position 5 | 100.97 | mm | 0.404 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
