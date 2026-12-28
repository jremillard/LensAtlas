# Zoom lens, 10 elements, 6.29 to 13.84 mm, f/3.54 to 4.5

- lens: US8665530B2/example-1
- source: US8665530B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.29 to 13.84
- f_number: 3.54 to 4.5
- half_field_deg: 33.06 to 15.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 7 aspheric surfaces. The focal length is 6.29 to 13.84 mm at f/3.54 to
4.5, with a half field of 33.06 to 15.18 degrees. The table gives 5 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d19 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.29 | 3.54 | 33.065 | 0.4 | 5.68 | 3.64 | 3.39 | 2.24 | 0.963427 |
| 2 | 10.64 | 4.21 | 19.55 | 2.88 | 3.21 | 1.87 | 3.25 | 4.16 | 0.911893 |
| 3 | 18 | 4.52 | 11.665 | 5.68 | 0.4 | 1 | 2.89 | 5.39 | 0.912315 |
| 4 | 8.18 | 3.84 | 25.155 | 1.71 | 4.37 | 2.82 | 3.37 | 3.07 | 0.957769 |
| 5 | 13.84 | 4.5 | 15.175 | 4.13 | 1.95 | 1.12 | 3.14 | 5.02 | 0.905748 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 241.92 | 0.7 | 1.94595 / 17.98 | element 1 |
| 3 | 11.157 | 1.2 | air |  |
| 4 | infinity | 7.4 | 1.90366 / 31.32 |  |
| 5 | infinity | 0.2 | air |  |
| 6 | 11.463 | 1.74 | 1.8061 / 40.88 | element 2, asphere |
| 7 | -18.11 | d7 | air | asphere |
| 8 | -23.345 | 0.5 | 1.883 / 40.76 | element 3 |
| 9 | 11.119 | 0.56 | air |  |
| 10 | -22.303 | 0.5 | 1.80041 / 46.56 | element 4 |
| 11 | 8.361 | 1.17 | 1.92286 / 18.9 | element 5 |
| 12 | 52.372 | d12 | air |  |
| 13 | 8.409 | 0.97 | 1.53367 / 55.82 | element 6, asphere |
| 14 | infinity | 0.4 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 5.124 | 2.27 | 1.5712 / 67.93 | element 7, asphere |
| 17 | -8.214 | 0.05 | air | asphere |
| 18 | 7.873 | 0.69 | 1.90936 / 20.78 | element 8 |
| 19 | 4 | d19 | air |  |
| 20 | 16.931 | 0.6 | 1.85596 / 20.19 | element 9 |
| 21 | 4.835 | d21 | air |  |
| 22 | 36.404 | 2.11 | 1.63493 / 23.9 | element 10, asphere |
| 23 | -14.649 | 0 | air | asphere |
| 24 | infinity | 0.2 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | -0.774 | -6.99084E-05 | -1.63964E-06 |
| 7 | -0.604 | 1.85716E-05 | -1.06515E-06 |
| 13 | -1.175 | 3.4507E-05 | -1.393E-05 |
| 16 | -2.714 | 1.15704E-03 | -2.57943E-06 |
| 17 | 0 | 1.77061E-03 | -1.33371E-05 |
| 22 | -5 | -1.33394E-04 | 1.40162E-05 |
| 23 | 0 | -1.06788E-03 | 2.28369E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.29 | mm | 0.0252 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.64 | mm | 0.0426 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 8.18 | mm | 0.0327 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 13.84 | mm | 0.0554 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
