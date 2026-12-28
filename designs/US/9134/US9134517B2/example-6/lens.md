# Zoom lens, 13 elements, 12.62 to 100.95 mm, f/3.93 to 6.52

- lens: US9134517B2/example-6
- source: US9134517B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.62 to 100.95
- f_number: 3.93 to 6.52
- half_field_deg: 45.77 to 6.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 5 aspheric surfaces. The focal length is 12.62 to 100.95 mm at f/3.93
to 6.52, with a half field of 45.77 to 6.09 degrees. The table gives 3 positions.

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
| 1 | 12.62 | 3.93 | 45.77 | 0.5 | 26.45 | 3.5 | 3 |
| 2 | 35.14 | 5.89 | 17.27 | 12.28 | 9.59 | 8.17 | 15.01 |
| 3 | 100.95 | 6.52 | 6.09 | 37.07 | 1.5 | 11.07 | 15.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70 | 2.1 | 1.80518 / 25.42 | element 1 |
| 2 | 45.071 | 0.2 | air |  |
| 3 | 45.614 | 5.1 | 1.497 / 81.61 | element 2 |
| 4 | 271.987 | 0.15 | air |  |
| 5 | 43.289 | 3.91 | 1.64 / 60.08 | element 3 |
| 6 | 159.86 | d6 | air |  |
| 7 | 98.029 | 0.9 | 1.91082 / 35.25 | element 4 |
| 8 | 11.33 | 6.12 | air |  |
| 9 | -27.731 | 1 | 1.85135 / 40.1 | element 5, asphere |
| 10 | -151.182 | 0.5 | air | asphere |
| 11 | 80.927 | 2.64 | 1.94595 / 17.98 | element 6 |
| 12 | -40.912 | 1.47 | air |  |
| 13 | -18.168 | 0.9 | 1.816 / 46.62 | element 7 |
| 14 | -33.48 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 13.06 | 3.2 | 1.58313 / 59.38 | element 8, asphere |
| 17 | -36.965 | 3.8 | air | asphere |
| 18 | 39.969 | 0.9 | 1.90366 / 31.32 | element 9 |
| 19 | 8.912 | 3.8 | 1.51823 / 58.9 | element 10 |
| 20 | -20.173 | d20 | air |  |
| 21 | -157.178 | 1 | 1.6968 / 55.53 | element 11 |
| 22 | 19.408 | 1.5 | air |  |
| 23 | 91.034 | 1.12 | 1.52542 / 55.78 | element 12, asphere |
| 24 | 26.894 | d24 | air |  |
| 25 | 179.631 | 4.74 | 1.497 / 81.61 | element 13 |
| 26 | -22.953 | 12.84 | air |  |
| 27 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0.153 | -2.10594E-05 | -2.68527E-07 | 3.31699E-10 |
| 10 | 0 | -4.55193E-05 | -2.8031E-07 | 7.62992E-10 |
| 16 | -1.195 | 2.63742E-05 | 2.92325E-07 | 5.80409E-10 |
| 17 | 0 | 6.9183E-05 | 7.25599E-08 | 3.6852E-10 |
| 23 | 0 | -2.50218E-05 | 1.97337E-07 | 2.7125E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.62 | mm | 0.0505 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.77 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 35.14 | mm | 0.141 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.27 deg, position 2 | 11.15 | mm | 0.223 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 100.95 | mm | 0.404 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.09 deg, position 3 | 11.15 | mm | 0.223 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
