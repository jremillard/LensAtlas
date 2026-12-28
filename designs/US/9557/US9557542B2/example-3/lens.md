# Zoom lens, 11 elements, 14.6 to 100.45 mm, f/4.01 to 6.42

- lens: US9557542B2/example-3
- source: US9557542B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 14.6 to 100.45
- f_number: 4.01 to 6.42
- half_field_deg: 42.01 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 9 aspheric surfaces. The focal length is 14.6 to 100.45 mm at f/4.01
to 6.42, with a half field of 42.01 to 6.17 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 14.6 | 4.01 | 42.0145 | 0.5 | 25.46 | 3.41 | 15.8 |
| 2 | 23.58 | 4.99 | 25.906 | 1 | 14 | 4.12 | 21.88 |
| 3 | 38.19 | 5.33 | 15.909 | 7.91 | 6.68 | 5.67 | 22 |
| 4 | 61.84 | 5.29 | 9.854 | 17.09 | 3.21 | 5.07 | 22.61 |
| 5 | 100.45 | 6.42 | 6.169 | 20.9 | 1.5 | 2.4 | 36.79 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.811 | 1.1 | 2.00069 / 25.46 | element 1 |
| 2 | 42.114 | 0.1 | air |  |
| 3 | 41.822 | 4.69 | 1.497 / 81.61 | element 2 |
| 4 | -367.693 | 0.1 | air |  |
| 5 | 26.766 | 3.77 | 1.72916 / 54.68 | element 3 |
| 6 | 80 | d6 | air |  |
| 7 | -174.338 | 0.7 | 1.864 / 40.58 | element 4, asphere |
| 8 | 12.281 | 6.54 | air | asphere |
| 9 | -18.021 | 0.7 | 1.864 / 40.58 | element 5, asphere |
| 10 | -179.626 | 0.1 | air | asphere |
| 11 | 39.689 | 2.19 | 1.95906 / 17.47 | element 6 |
| 12 | -71.059 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 9.232 | 3.49 | 1.59201 / 67.02 | element 7, asphere |
| 15 | -69.21 | 1.19 | air | asphere |
| 16 | 79.46 | 0.7 | 1.883 / 40.76 | element 8 |
| 17 | 6.927 | 4.47 | 1.55332 / 71.68 | element 9 |
| 18 | -13.308 | d18 | air | asphere |
| 19 | -69.413 | 0.7 | 1.64 / 60.08 | element 10 |
| 20 | 10.866 | 1.95 | air |  |
| 21 | 14 | 1.25 | 1.52542 / 55.78 | element 11, asphere |
| 22 | 22.894 | d22 | air | asphere |
| 23 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 5.8901E-05 | -2.19487E-07 | 5.14664E-10 |
| 8 | 0 | 7.65701E-06 | 2.86534E-07 | -1.20402E-09 |
| 9 | 0 | -8.96556E-05 | 6.07946E-07 | 0 |
| 10 | 0 | -4.04053E-05 | 7.63189E-07 | 0 |
| 14 | -0.625 | 5.874E-05 | 5.05523E-07 | 1.14858E-08 |
| 15 | 0 | 1.88528E-04 | -4.65834E-07 | 0 |
| 18 | 0 | 4.50775E-05 | 3.3349E-07 | 0 |
| 21 | 0 | 2.57676E-06 | 8.807E-08 | 0 |
| 22 | 0 | -5E-05 | -7E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.6 | mm | 0.0584 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.0145 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 23.58 | mm | 0.0943 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 38.19 | mm | 0.153 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 61.84 | mm | 0.247 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 100.45 | mm | 0.402 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
