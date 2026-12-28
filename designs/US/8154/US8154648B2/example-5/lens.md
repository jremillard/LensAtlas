# Zoom lens, 8 elements, 5.02 to 23.86 mm, f/2.86 to 6

- lens: US8154648B2/example-5
- source: US8154648B2
- example: Example 5, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.02 to 23.86
- f_number: 2.86 to 6
- half_field_deg: 41.81 to 8.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 8 elements and 8 aspheric surfaces. The focal length is 5.02 to 23.86 mm at
f/2.86 to 6, with a half field of 41.81 to 8.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 5.02 | 2.86 | 41.81 | 17.29 | 3.64 | 2.88 |
| 2 | 11.41 | 4.53 | 18.325 | 5.69 | 10.39 | 1.99 |
| 3 | 23.86 | 6 | 8.75 | 0.2 | 21.35 | 2.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -125.379 | 0.85 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.533 | 1.53 | air | asphere |
| 3 | 10.567 | 1.76 | 2.00178 / 19.3 | element 2 |
| 4 | 21.169 | d4 | air | asphere |
| 5 | infinity | 0 | air |  |
| 6 | 4.591 | 1.6 | 1.58313 / 59.38 | element 3, asphere |
| 7 | 32.489 | 0.1 | air | asphere |
| 8 | 10.167 | 1.01 | 1.883 / 40.76 | element 4 |
| 9 | 14.013 | 0.6 | 1.84666 / 23.78 | element 5 |
| 10 | 3.99 | 0.6 | air |  |
| 11 | 8.61 | 1 | 1.65475 / 38.56 | element 6 |
| 12 | -35.265 | 0.3 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -14.6 | 1.81 | 1.55332 / 71.68 | element 7, asphere |
| 15 | -6.184 | d15 | air | asphere |
| 16 | -6.509 | 0.85 | 1.5254 / 56.25 | element 8, asphere |
| 17 | -16.639 | 0.3 | air |  |
| 18 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.62111E-04 | -6.07086E-06 | 5.9697E-08 | 0 |
| 2 | 0 | 1.2231E-04 | -1.34058E-05 | -1.94237E-07 | 0 |
| 4 | 0 | -1.65315E-04 | 3.772E-06 | -3.58859E-08 | 0 |
| 6 | 0 | -5.94521E-04 | -1.58611E-05 | 3.19594E-07 | 0 |
| 7 | 0 | 2.30559E-04 | -3.27821E-06 | 2.12462E-06 | 0 |
| 14 | 0 | 6.53464E-05 | -1.31379E-04 | 7.46808E-06 | -3.35062E-09 |
| 15 | 0 | 1.36585E-03 | -1.67655E-04 | 7.06557E-06 | 3.48165E-08 |
| 16 | 0 | 2.4134E-03 | -2.91695E-04 | 1.12706E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.02 | mm | 0.0201 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.81 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 11.41 | mm | 0.0456 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 23.86 | mm | 0.0954 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
