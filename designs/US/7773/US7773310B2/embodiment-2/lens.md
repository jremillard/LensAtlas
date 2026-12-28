# Zoom lens, 11 elements, 4.57 to 25.16 mm, f/2.52 to 3.12

- lens: US7773310B2/embodiment-2
- source: US7773310B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.57 to 25.16
- f_number: 2.52 to 3.12
- half_field_deg: 36.23 to 6.41
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 11
elements and 5 aspheric surfaces. The focal length is 4.57 to 25.16 mm at f/2.52 to 3.12, with a
half field of 36.23 to 6.41 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.57 | 2.519 | 36.232 | 0.5 | 11.493 | 6.458 | 1.251 |
| 2 | 11.754 | 2.574 | 13.829 | 6.846 | 5.147 | 4.016 | 3.693 |
| 3 | 25.16 | 3.123 | 6.41 | 10.559 | 1.434 | 4.013 | 3.691 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -125.18 | 0.7386 | 1.84666 / 23.78 | element 1 |
| 2 | 21.2 | 1.8614 | 1.618 / 63.39 | element 2 |
| 3 | 119.19 | 1.7361 | air |  |
| 4 | infinity | 7.5046 | 1.834 / 37.34 |  |
| 5 | infinity | 7.5046 | 1.834 / 37.34 |  |
| 6 | infinity | 0.2 | air |  |
| 7 | 14.2 | 3.0212 | 1.62263 / 58.16 | element 3, asphere |
| 8 | -24.7 | d8 | air | asphere |
| 9 | -141.7 | 0.7 | 1.883 / 40.8 | element 4 |
| 10 | 7.39 | 1.0096 | air |  |
| 11 | -7.83 | 0.7097 | 1.83481 / 42.72 | element 5 |
| 12 | 7.06 | 1.4626 | 1.92286 / 20.88 | element 6 |
| 13 | -60.3 | d13 | air |  |
| 14 | infinity | 1.2 | air | stop |
| 15 | 10.66 | 1.8405 | 1.62263 / 58.16 | element 7, asphere |
| 16 | -28.05 | d16 | air | asphere |
| 17 | 22.74 | 2.2968 | 1.80139 / 45.45 | element 8, asphere |
| 18 | -9.02 | 0.747 | 1.92286 / 20.88 | element 9 |
| 19 | -20.59 | d19 | air |  |
| 20 | -119.96 | 0.7 | 1.90366 / 31.32 | element 10 |
| 21 | 5.7 | 2.438 | 1.48749 / 70.44 | element 11 |
| 22 | -10.44 | 5.0636 | air |  |
| 23 | infinity | 1.12 | 1.55232 / 63.4 |  |
| 24 | infinity | 0.43 | 1.56384 / 60.83 |  |
| 25 | infinity | 1 | air |  |
| 26 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 27 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -3.48337E-05 | -5.79595E-08 | -3.03481E-10 |
| 8 | 0 | 6.86634E-05 | -1.85722E-07 | 5.92016E-10 |
| 15 | 0 | -2.05601E-04 | -5.12977E-06 | -1.44324E-08 |
| 16 | 0 | 1.45573E-05 | -4.64679E-06 | -2.9408E-08 |
| 17 | 0 | -1.84066E-04 | 7.11174E-07 | 2.96146E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.57 | mm | 0.0183 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 11.754 | mm | 0.047 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 25.16 | mm | 0.101 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
