# Zoom lens, 16 elements, 4.43 to 346.504 mm, f/3.1 to 6.85

- lens: US10816781B2/table-3
- source: US10816781B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 346.504
- f_number: 3.1 to 6.85
- half_field_deg: 43.47 to 0.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 16 elements and 3 aspheric surfaces. The focal length is 4.43
to 346.504 mm at f/3.1 to 6.85, with a half field of 43.47 to 0.65 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d7 | d14 | d22 | d25 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 3.09863 | 43.4725 | 0.8 | 61.58986 | 2.80178 | 11.5754 | 3.60706 | 1.300017 |
| 2 | 39.179 | 4.57242 | 5.6976 | 65.2982 | 16.55966 | 17.33563 | 12.3 | 2.28669 | 1.300094 |
| 3 | 346.504 | 6.84974 | 0.651 | 96.41213 | 1.75 | 19.5971 | 27.45116 | 0.4 | 1.299935 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 684.3944 | 2.3 | 1.7859 / 44.1699 | element 1 |
| 2 | 88.5883 | 7.4292 | 1.437001 / 95.1004 | element 2 |
| 3 | -286.79 | 0.1 | air |  |
| 4 | 87.7854 | 6.0709 | 1.49782 / 82.5713 | element 3 |
| 5 | 4722.6942 | 0.1 | air |  |
| 6 | 94.2199 | 4.7668 | 1.49782 / 82.5713 | element 4 |
| 7 | 336.7415 | d7 | air |  |
| 8 | 179.2706 | 1 | 1.83481 / 42.7334 | element 5 |
| 9 | 14.6897 | 5.9573 | air |  |
| 10 | -25.1944 | 0.8 | 1.744 / 44.8042 | element 6 |
| 11 | 17.2656 | 3.4603 | 1.92286 / 20.8804 | element 7 |
| 12 | -64.8896 | 1.2728 | air |  |
| 13 | -19.4404 | 0.7 | 1.7859 / 44.1699 | element 8 |
| 14 | -82.5 | d14 | air |  |
| 15 | infinity | 0.75 | air | stop |
| 16 | 12.4672 | 2.6305 | 1.553319 / 71.6846 | element 9, asphere |
| 17 | -59.9456 | 2.3724 | air | asphere |
| 18 | 25.5702 | 0.999 | 1.903658 / 31.315 | element 10 |
| 19 | 12 | 3.2 | air |  |
| 20 | 19.094 | 0.5 | 1.8044 / 39.6073 | element 11 |
| 21 | 14.0398 | 2.8805 | 1.49782 / 82.5713 | element 12 |
| 22 | -24.166 | d22 | air |  |
| 23 | 93.5777 | 2.2752 | 1.53172 / 48.7796 | element 13 |
| 24 | -24.8694 | 0.5 | 1.49782 / 82.5713 | element 14 |
| 25 | 14.9217 | d25 | air |  |
| 26 | 25.2736 | 1.8147 | 1.58913 / 61.15 | element 15, asphere |
| 27 | -27.44 | 0.5 | 1.80518 / 25.4483 | element 16 |
| 28 | -65 | d28 | air |  |
| 29 | infinity | 0.71 | 1.5168 / 63.8807 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | -3.4837E-05 | -3.7395E-07 | 4.0089E-09 |
| 17 | 0 | 5.8798E-05 | -3.9831E-07 | 5.8745E-09 |
| 26 | 0 | -1.1977E-04 | 1.5724E-06 | -4.7608E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 39.179 | mm | 0.157 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 346.504 | mm | 1.39 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.3 | mm | 0.173 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
