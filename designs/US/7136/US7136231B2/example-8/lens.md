# Zoom lens, 18 elements, 28.8 to 290.99 mm, f/3.99 to 5.9

- lens: US7136231B2/example-8
- source: US7136231B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 290.99
- f_number: 3.99 to 5.9
- half_field_deg: 38.42 to 4.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 18 elements and 3
aspheric surfaces. The focal length is 28.8 to 290.99 mm at f/3.99 to 5.9, with a half field of
38.42 to 4.13 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d26 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.99 | 38.425 | 1.5536 | 27.3832 | 6.0825 | 39.56871 |
| 2 | 100 | 5.31 | 11.865 | 35.968 | 12.267 | 2.2082 | 75.27933 |
| 3 | 290.99 | 5.9 | 4.135 | 60.9566 | 1 | 1.5269 | 91.825438 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.2544 | 1.9 | 1.84666 / 23.78 | element 1 |
| 2 | 67.4338 | 7.6 | 1.497 / 81.61 | element 2 |
| 3 | -870.3714 | 0.1 | air |  |
| 4 | 63.9756 | 4.95 | 1.497 / 81.61 | element 3 |
| 5 | 169.1582 | d5 | air |  |
| 6 | 170.7827 | 0.2 | 1.51742 / 52.42 | element 4, asphere |
| 7 | 116.1866 | 1.15 | 1.72916 / 54.66 | element 5 |
| 8 | 17.5797 | 6.35 | air |  |
| 9 | -44.134 | 1 | 1.7725 / 49.61 | element 6 |
| 10 | 69.9097 | 0.1 | air |  |
| 11 | 37.252 | 4.3 | 1.84666 / 23.78 | element 7 |
| 12 | -47.1656 | 1.85 | air |  |
| 13 | -25.1574 | 0.9 | 1.83481 / 42.72 | element 8 |
| 14 | -206.1842 | d14 | air |  |
| 15 | 22.9038 | 5.25 | 1.62041 / 60.29 | element 9 |
| 16 | -75.3318 | 0.8 | 1.8061 / 40.94 | element 10 |
| 17 | 1045.3379 | 0.1 | air |  |
| 18 | 100 | 1.45 | 1.58913 / 61.18 | element 11, asphere |
| 19 | 167.7113 | 1 | air |  |
| 20 | infinity | 4.75 | air | stop |
| 21 | 33.2835 | 4.75 | 1.603 / 65.47 | element 12 |
| 22 | -32.1197 | 0.8 | 1.80518 / 25.43 | element 13 |
| 23 | -82.2892 | 3.2 | air |  |
| 24 | -23.5322 | 0.8 | 1.834 / 37.17 | element 14 |
| 25 | 323.3398 | 1.8 | 1.58913 / 61.18 | element 15 |
| 26 | -277.1591 | d26 | air |  |
| 27 | 106.3107 | 5.5 | 1.58913 / 61.18 | element 16 |
| 28 | -31.4892 | 0.1 | air | asphere |
| 29 | 126.8073 | 8.1 | 1.6668 / 33.04 | element 17 |
| 30 | -15.4408 | 0.9 | 1.83481 / 42.72 | element 18 |
| 31 | 233.8464 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -6.3669 | 6.2843E-06 | 7.317E-09 | -6.0486E-11 | 1.9131E-13 |
| 18 | 0 | -2.8655E-06 | 7.408E-09 | 3.4886E-11 | -1.9586E-14 |
| 28 | 0 | 1.1991E-05 | -8.1306E-09 | 1.085E-10 | -7.3969E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.5688 | mm | 0.158 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 75.2798 | mm | 0.301 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 290.99 | mm | 1.16 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 91.8252 | mm | 0.367 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
