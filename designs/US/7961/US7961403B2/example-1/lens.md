# Zoom lens, 10 elements, 6 to 12.04 mm, f/3.6 to 3.99

- lens: US7961403B2/example-1
- source: US7961403B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6 to 12.04
- f_number: 3.6 to 3.99
- half_field_deg: 31.02 to 17.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and one aspheric surface. The focal length is 6 to 12.04 mm
at f/3.6 to 3.99, with a half field of 31.02 to 17.84 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 3.6 | 31.02 | 0.6 | 29.74 | 4.62 | 7.12 |
| 2 | 23.98 | 4.42 | 9.18 | 15.79 | 8.98 | 3.62 | 13.84 |
| 3 | 71.98 | 4.94 | 3.08 | 25.62 | 1.04 | 13.95 | 7.97 |
| 4 | 44.18 | 4.65 | 5.01 | 21.74 | 3.84 | 5.95 | 14.16 |
| 5 | 12.04 | 3.99 | 17.84 | 8.59 | 17 | 3.94 | 10.55 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.439 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 32.907 | 4 | 1.51633 / 64.2 | element 2 |
| 3 | -167.445 | 0.2 | air |  |
| 4 | 27.301 | 2.7 | 1.58313 / 59.4 | element 3 |
| 5 | 100.035 | d5 | air |  |
| 6 | 256.527 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 7.841 | 3 | air |  |
| 8 | -623.051 | 0.5 | 1.713 / 53.9 | element 5 |
| 9 | 21.77 | 0.3 | air |  |
| 10 | 11.119 | 1.7 | 1.92286 / 18.9 | element 6 |
| 11 | 19.586 | d11 | air |  |
| 12 | infinity | -0.3 | air | stop |
| 13 | 8.112 | 2.3 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -38.762 | 3 | air |  |
| 15 | 14.902 | 0.5 | 1.84666 / 23.9 | element 8 |
| 16 | 6.729 | 0.9 | air |  |
| 17 | 23.425 | 1.3 | 1.51633 / 64.1 | element 9 |
| 18 | 566.319 | 1 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 14.19 | 2.2 | 1.48749 / 70.2 | element 10 |
| 21 | -116.898 | d21 | air |  |
| 22 | infinity | 1 | 1.49831 / 65.1 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.909166 | -4.31754E-05 | 3.48961E-07 | 1.04721E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.29 | mm | 0.0332 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 23.98 | mm | 0.0959 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.01 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 71.98 | mm | 0.288 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.14 | mm | 0.0366 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 44.18 | mm | 0.177 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 15.33 | mm | 0.0613 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 12.04 | mm | 0.0482 | printed | TABLE-US-00001 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 11.72 | mm | 0.0469 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
