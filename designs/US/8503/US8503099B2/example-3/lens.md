# Zoom lens, 11 elements, 6.49 to 18.35 mm, f/3.46 to 4.41

- lens: US8503099B2/example-3
- source: US8503099B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.49 to 18.35
- f_number: 3.46 to 4.41
- half_field_deg: 31.72 to 11.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system and optical apparatus using the
same". It has 11 elements and 4 aspheric surfaces. The focal length is 6.49 to 18.35 mm at f/3.46 to
4.41, with a half field of 31.72 to 11.26 degrees. The table gives 3 positions.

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
| 1 | 6.49 | 3.46 | 31.72 | 1.3281 | 6.9247 | 4.7633 | 5.7268 | 0.599747 |
| 2 | 12.42 | 4.04 | 16.6 | 5.1577 | 3.095 | 2.4074 | 8.0827 | 0.599678 |
| 3 | 18.35 | 4.41 | 11.26 | 7.2028 | 1.05 | 1.2377 | 9.2525 | 0.599495 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.7718 | 0.8 | 1.94595 / 17.98 | element 1 |
| 2 | 11.7461 | 2.5 | air |  |
| 3 | infinity | 9 | 1.83481 / 42.71 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 13.9344 | 2.6 | 1.77377 / 47.18 | element 2, asphere |
| 6 | -27.5986 | d6 | air |  |
| 7 | -61.3807 | 0.9 | 1.8208 / 42.71 | element 3 |
| 8 | 8.9234 | 1.4 | air | asphere |
| 9 | -12.0258 | 0.8 | 1.816 / 46.62 | element 4 |
| 10 | 11.6524 | 1.35 | 1.94595 / 17.98 | element 5 |
| 11 | -97.7336 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 7.7058 | 1.5 | 1.68863 / 52.85 | element 6, asphere |
| 14 | -25.972 | 0.15 | air |  |
| 15 | 13.8124 | 1.9 | 1.6516 / 58.55 | element 7 |
| 16 | -4.5044 | 0.8 | 1.83481 / 42.71 | element 8 |
| 17 | 9.1795 | d17 | air |  |
| 18 | 10.2475 | 2.15 | 1.58913 / 61.16 | element 9 |
| 19 | -10.8582 | 0.1 | air | asphere |
| 20 | 6.9779 | 2.15 | 1.48749 / 70.23 | element 10 |
| 21 | -13.5284 | 0.8 | 1.79504 / 28.54 | element 11 |
| 22 | 5.9758 | d22 | air |  |
| 23 | infinity | 0.65 | 1.54437 / 70.51 |  |
| 24 | infinity | 0.4 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -2.5628 | 5.9482E-05 | -5.0922E-07 | 3.3737E-09 | -3.2731E-11 |
| 8 | -10 | 1.6926E-03 | -5.791E-05 | 6.6386E-07 | 9.8033E-08 |
| 13 | -0.5521 | 1.1451E-04 | 2.1327E-05 | -1.1862E-06 | 1.2675E-07 |
| 19 | -10 | -5.6183E-04 | 3.8657E-05 | -1.1222E-06 | 2.5253E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.49 | mm | 0.026 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5998 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 12.42 | mm | 0.0497 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5997 | mm | 0.00621 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 18.35 | mm | 0.0734 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5997 | mm | 0.00918 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
