# Zoom lens, 8 elements, 5.1 to 48.56 mm, f/6.01 to 11

- lens: US7643224B2/example-3
- source: US7643224B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.1 to 48.56
- f_number: 6.01 to 11
- half_field_deg: 38.96 to 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 8 elements and 8 aspheric surfaces. The focal length is 5.1 to 48.56 mm at f/6.01
to 11, with a half field of 38.96 to 4.7 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 6.01 | 38.96 | 0.3 | 9.19 | 1.77 | 7.43 |
| 2 | 17.01 | 7.95 | 11.715 | 7.51 | 3.97 | 8.11 | 6.88 |
| 3 | 25.99 | 8.76 | 7.865 | 9.29 | 2.26 | 10.74 | 5.85 |
| 4 | 48.56 | 11 | 4.695 | 11.21 | 0.3 | 15.36 | 0.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.468 | 0.6 | 1.94595 / 17.98 | element 1 |
| 2 | 11.669 | 4 | 1.7725 / 49.6 | element 2 |
| 3 | -298.514 | d3 | air | asphere |
| 4 | -35.694 | 0.5 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 5.25 | 1.5 | air | asphere |
| 6 | 41.185 | 0.5 | 1.7725 / 49.6 | element 4, asphere |
| 7 | 6.7 | 1.6 | 1.94595 / 17.98 | element 5 |
| 8 | 21.527 | d8 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 4.099 | 2.05 | 1.497 / 81.54 | element 6, asphere |
| 11 | -10.634 | 0.1 | air | asphere |
| 12 | 4.996 | 0.4 | 2.0017 / 20.64 | element 7 |
| 13 | 3.471 | d13 | air |  |
| 14 | -10.082 | 1.6 | 1.7432 / 49.34 | element 8, asphere |
| 15 | -5.932 | d15 | air | asphere |
| 16 | infinity | 0.3 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.3 | air |  |
| 18 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.79166E-05 | -9.61223E-08 | 0 | 0 |
| 4 | 0 | 6.02597E-04 | -3.67937E-05 | 9.10591E-07 | -7.79624E-09 |
| 5 | 0 | 6.24667E-04 | 6.02647E-05 | -2.20783E-06 | -1.71665E-08 |
| 6 | 0 | 9.3386E-04 | 3.93633E-05 | 0 | 0 |
| 10 | 0 | -2.4442E-03 | -1.76979E-05 | -3.796E-06 | -7.36605E-08 |
| 11 | 0 | 1.9865E-04 | -4.57669E-05 | 2.54073E-06 | -2.62988E-08 |
| 14 | 0 | 1.16049E-03 | -2.06578E-05 | 0 | 0 |
| 15 | 0 | 1.54681E-03 | -7.3355E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.49 | mm | 0.034 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.96 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 17.01 | mm | 0.068 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.95 | mm | 0.0318 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 25.99 | mm | 0.104 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.92 | mm | 0.0277 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 48.56 | mm | 0.194 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 1.13 | mm | 0.0243 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
