# Zoom lens, 14 elements, 3.49 to 290 mm, f/3.5 to 8

- lens: US9866758B2/example-6
- source: US9866758B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.49 to 290
- f_number: 3.5 to 8
- half_field_deg: 41.58 to 0.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 4 aspheric surfaces. The focal length is 3.49 to 290 mm
at f/3.5 to 8, with a half field of 41.58 to 0.77 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.49 | 3.5 | 41.58 | 0.75 | 28.81 | 19.72 | 5.29 | 7.97 |
| 2 | 11.78 | 4.5 | 18.21 | 7.42 | 6.13 | 10.03 | 19 | 13.92 |
| 3 | 290 | 8 | 0.77 | 78.69 | 0.4 | 0.09 | 42.53 | 2.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.159 | 1.45 | 1.83481 / 42.7 | element 1 |
| 2 | 53.829 | 6.8 | 1.43875 / 94.9 | element 2 |
| 3 | -185.113 | 0.05 | air |  |
| 4 | 46.447 | 4.65 | 1.43875 / 94.9 | element 3 |
| 5 | 182.26 | d5 | air |  |
| 6 | -539.006 | 0.75 | 1.883 / 40.8 | element 4 |
| 7 | 8.496 | 3.21 | air |  |
| 8 | 41.656 | 0.6 | 1.85135 / 40.1 | element 5, asphere |
| 9 | 18.769 | 2.33 | air | asphere |
| 10 | -46.872 | 0.6 | 2.001 / 29.1 | element 6 |
| 11 | 46.872 | 0.1 | air |  |
| 12 | 21.507 | 2.5 | 1.95906 / 17.5 | element 7 |
| 13 | -83.989 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 10.068 | 3.6 | 1.55332 / 71.7 | element 8, asphere |
| 16 | -47.055 | 1.09 | air | asphere |
| 17 | 24.823 | 0.6 | 1.804 / 46.6 | element 9 |
| 18 | 11.007 | 0.25 | air |  |
| 19 | 12.827 | 0.6 | 2.001 / 29.1 | element 10 |
| 20 | 8.694 | 3.25 | 1.497 / 81.5 | element 11 |
| 21 | -33.176 | 0.66 | air |  |
| 22 | 35.805 | 0.7 | 1.48749 / 70.2 | element 12 |
| 23 | 13.171 | d23 | air |  |
| 24 | 25.959 | 2.25 | 1.883 / 40.8 | element 13 |
| 25 | -30.69 | 0.5 | 2.00069 / 25.5 | element 14 |
| 26 | 249.251 | d26 | air |  |
| 27 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 1.38992E-04 | -2.45174E-06 | 6.04259E-08 |
| 9 | 0 | 9.55537E-05 | -2.48598E-07 | 5.31277E-09 |
| 15 | -0.906973 | -1.27074E-05 | 1.89998E-06 | -5.60601E-09 |
| 16 | 0 | 2.77052E-05 | 2.31537E-06 | -1.67388E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.49 | mm | 0.014 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 11.78 | mm | 0.0471 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.45 | mm | 0.0618 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 290 | mm | 1.16 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.37 | mm | 0.145 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
