# Zoom lens, 8 elements, 4.53 to 21.74 mm, f/3.5 to 6

- lens: US8023199B2/example-9
- source: US8023199B2
- example: Numerical Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.53 to 21.74
- f_number: 3.5 to 6
- half_field_deg: 45.54 to 9.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 8 elements and 7 aspheric surfaces. The focal length is 4.53 to 21.74 mm at f/3.5
to 6, with a half field of 45.54 to 9.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.53 | 3.5 | 45.54 | 17.86 | 1.59 | 2.51 |
| 2 | 9.8 | 5.09 | 21.01 | 6.3 | 6.48 | 3.28 |
| 3 | 21.74 | 6 | 9.695 | 1.5 | 20.27 | 2.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.955 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.7 | 1.68 | air | asphere |
| 3 | 10.187 | 2 | 2.0017 / 20.6 | element 2, asphere |
| 4 | 28.354 | d4 | air | asphere |
| 5 | infinity | 0.3 | air | stop |
| 6 | 5.349 | 2 | 1.69839 / 56.54 | element 3, asphere |
| 7 | -20.502 | 0.1 | air | asphere |
| 8 | 10.179 | 1.75 | 1.83481 / 42.71 | element 4 |
| 9 | -6.909 | 0.6 | 1.90366 / 31.32 | element 5 |
| 10 | 3.436 | 0.6 | air |  |
| 11 | 4.386 | 1.1 | 1.497 / 81.54 | element 6 |
| 12 | 5.639 | d12 | air |  |
| 13 | 604.034 | 1.6 | 1.85135 / 40.1 | element 7 |
| 14 | -15.867 | d14 | air | asphere |
| 15 | 32.429 | 1.2 | 1.51633 / 64.14 | element 8 |
| 16 | -27.967 | 0.05 | air |  |
| 17 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.4 | air |  |
| 19 | infinity | 0.4 | 1.517 / 64.2 |  |
| 20 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.48695E-04 | -8.28778E-06 | 3.64347E-08 | 0 |
| 2 | -3.135 | 1.05147E-03 | 2.82178E-06 | -3.13378E-07 | 2.41864E-09 |
| 3 | 0 | -3.66588E-04 | 0 | 0 | 0 |
| 4 | 0 | -1.53752E-04 | -1.82943E-06 | -4.03432E-08 | 0 |
| 6 | -0.268 | -3.67676E-04 | 3.58032E-05 | -5.87865E-06 | 7.546E-07 |
| 7 | 0 | 5.45277E-04 | 1.54624E-05 | -2.83367E-06 | 8.31427E-07 |
| 14 | 0 | 2.47487E-04 | -4.26395E-06 | 5.59056E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.53 | mm | 0.0181 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.34 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.54 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 9.8 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.34 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 21.74 | mm | 0.087 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.33 | mm | 0.0109 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 1.3492): printed BF 1.33 is the air-converted sum of the
  tele spaces; the paraxial focus of the rounded table is at 1.349.
