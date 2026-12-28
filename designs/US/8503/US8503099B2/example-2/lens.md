# Zoom lens, 11 elements, 6.49 to 18.35 mm, f/3.28 to 4.4

- lens: US8503099B2/example-2
- source: US8503099B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.49 to 18.35
- f_number: 3.28 to 4.4
- half_field_deg: 31.73 to 11.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system and optical apparatus using the
same". It has 11 elements and 4 aspheric surfaces. The focal length is 6.49 to 18.35 mm at f/3.28 to
4.4, with a half field of 31.73 to 11.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.49 | 3.28 | 31.725 | 1.3733 | 7.3787 | 5.0253 | 5.9477 | 0.586931 |
| 2 | 12.42 | 3.89 | 16.6 | 5.6158 | 3.1362 | 2.6114 | 8.3616 | 0.58295 |
| 3 | 18.35 | 4.4 | 11.26 | 7.702 | 1.05 | 1.1 | 9.873 | 0.58017 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.5 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 9.9772 | 2.95 | air |  |
| 3 | infinity | 8.5 | 1.83481 / 42.71 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 16.6 | 2.63 | 1.77377 / 47.18 | element 2, asphere |
| 6 | -24.8401 | d6 | air |  |
| 7 | 74.7674 | 1 | 1.8208 / 42.71 | element 3 |
| 8 | 9.4961 | 1.39 | air | asphere |
| 9 | -10.0785 | 0.7 | 1.788 / 47.37 | element 4 |
| 10 | 11.0108 | 1.35 | 1.92286 / 18.9 | element 5 |
| 11 | -140.1574 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 7.2743 | 1.39 | 1.6935 / 53.2 | element 6, asphere |
| 14 | -26.2141 | 0.15 | air |  |
| 15 | 13.0403 | 1.59 | 1.6516 / 58.55 | element 7 |
| 16 | -5.7472 | 0.7 | 1.83481 / 42.71 | element 8 |
| 17 | 7 | d17 | air |  |
| 18 | 9.8799 | 1.69 | 1.58913 / 61.16 | element 9 |
| 19 | -11.2538 | 0.1 | air | asphere |
| 20 | 6.8394 | 2.19 | 1.48749 / 70.23 | element 10 |
| 21 | -15.4997 | 0.8 | 1.79504 / 28.54 | element 11 |
| 22 | 6.0883 | d22 | air |  |
| 23 | infinity | 0.65 | 1.54437 / 70.51 |  |
| 24 | infinity | 0.4 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -2.5215 | 3.9133E-05 | -1.9315E-07 | 3.1162E-09 | -3.5747E-11 |
| 8 | -10 | 1.4631E-03 | -4.9164E-05 | 2.1048E-06 | -2.6229E-08 |
| 13 | -0.689 | 4.3394E-05 | 1.0663E-05 | -4.6198E-07 | 4.5396E-08 |
| 19 | -2.761 | 1.0693E-04 | 6.5769E-06 | -2.4528E-07 | 8.6823E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.49 | mm | 0.026 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 12.42 | mm | 0.0497 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 18.35 | mm | 0.0734 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
