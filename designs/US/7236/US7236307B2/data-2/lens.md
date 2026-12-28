# Zoom lens, 9 elements, 6.1 to 23.18 mm, f/2.84 to 4.79

- lens: US7236307B2/data-2
- source: US7236307B2
- example: Numerical Data 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.1 to 23.18
- f_number: 2.84 to 4.79
- half_field_deg: 36.45 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and imaging apparatus using
the same". It has 9 elements and 3 aspheric surfaces. The focal length is 6.1 to 23.18 mm at f/2.84
to 4.79, with a half field of 36.45 to 11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.1 | 2.84 | 36.45 | 1.2 | 10.17 | 1.88 | 3.63 |
| 2 | 10.57 | 3.41 | 23 | 4.68 | 3.74 | 7.43 | 4.57 |
| 3 | 23.18 | 4.79 | 11 | 15.16 | 1.5 | 22.02 | 2.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.7 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 25.49 | 4.39 | 1.6935 / 53.21 | element 2 |
| 3 | -5428.7 | d3 | air |  |
| 4 | 434.51 | 1.2 | 1.7725 / 49.6 | element 3, asphere |
| 5 | 6.57 | 3.44 | air |  |
| 6 | 20.13 | 0.8 | 1.57135 / 52.95 | element 4 |
| 7 | 7.67 | 0.25 | air |  |
| 8 | 7.38 | 2.28 | 1.84666 / 23.78 | element 5 |
| 9 | 13.7 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 7.33 | 3.13 | 1.883 / 40.76 | element 6 |
| 12 | -23.95 | 0.37 | air |  |
| 13 | -11.17 | 1 | 1.80518 / 25.42 | element 7 |
| 14 | 7.46 | 0.61 | air |  |
| 15 | -1393.82 | 1.8 | 1.6935 / 53.21 | element 8, asphere |
| 16 | -8.72 | d16 | air | asphere |
| 17 | 12.6 | 4.23 | 1.497 / 81.54 | element 9 |
| 18 | -29.76 | d18 | air |  |
| 19 | infinity | 1.2 | 1.51633 / 64.14 |  |
| 20 | infinity | 1.56 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.6 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 72.2943 | 8.1508E-05 | -3.2708E-07 | 1.296E-10 |
| 15 | 0 | -6.9427E-04 | -2.6382E-05 | 1.7426E-06 |
| 16 | -0.017 | -2.9664E-04 | -2.9948E-05 | 1.267E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.57 | mm | 0.0423 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 23.18 | mm | 0.0927 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
