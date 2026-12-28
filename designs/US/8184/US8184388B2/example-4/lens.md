# Zoom lens, 10 elements, 6.564 to 19.104 mm, f/3.55 to 4.39

- lens: US8184388B2/example-4
- source: US8184388B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.564 to 19.104
- f_number: 3.55 to 4.39
- half_field_deg: 31.53 to 11.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 10 elements and 3 aspheric surfaces. The focal length
is 6.564 to 19.104 mm at f/3.55 to 4.39, with a half field of 31.53 to 11.03 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 6.5638 | 3.55 | 31.52895 | 0.65 | 9.73925 | 5.32091 | 8.35144 |
| 2 | 11.1334 | 3.9184 | 18.6528 | 5.62151 | 4.76068 | 3.26854 | 10.40377 |
| 3 | 19.1041 | 4.3909 | 11.03395 | 9.91999 | 0.47 | 1.18824 | 12.48418 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.5168 | 0.6 | 1.84666 / 23.78 | element 1 |
| 2 | 8.2725 | 2.21 | air |  |
| 3 | infinity | 8.8 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.25 | air |  |
| 5 | 20.1217 | 1.7 | 1.71999 / 50.23 | element 2 |
| 6 | -17.6536 | d6 | air |  |
| 7 | -27.242 | 0.54 | 1.7725 / 49.6 | element 3 |
| 8 | 24.1082 | 0.52 | air |  |
| 9 | 144700 | 0.52 | 1.7725 / 49.6 | element 4 |
| 10 | 5.9386 | 1.2 | 1.84666 / 23.78 | element 5 |
| 11 | 16.2895 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 9.9094 | 1.35 | 1.58913 / 61.14 | element 6, asphere |
| 14 | 32.1807 | d14 | air |  |
| 15 | 6.2434 | 3.2 | 1.6935 / 53.21 | element 7 |
| 16 | 61.3343 | 0.1 | 1.63387 / 23.38 | element 8 |
| 17 | 100 | 0.68 | 1.84666 / 23.78 | element 9 |
| 18 | 5.4906 | 0.35 | air |  |
| 19 | 5.557 | 2 | 1.52542 / 55.78 | element 10, asphere |
| 20 | 44.6917 | d20 | air | asphere |
| 21 | infinity | 0.42 | 1.55 / 67 |  |
| 22 | infinity | 0.5 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -9.1918E-05 | -1.045E-07 | 0 |
| 19 | 0 | -3.1583E-05 | 2.1705E-06 | 0 |
| 20 | 0 | 1.74E-03 | 3.47E-05 | 2.8E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5638 | mm | 0.0263 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.4522 | mm | 0.0418 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.52895 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 11.1334 | mm | 0.0445 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.5045 | mm | 0.05 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.6528 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 19.1041 | mm | 0.0764 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 14.5849 | mm | 0.0583 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.03395 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
