# Zoom lens, 8 elements, 5.49 to 15.66 mm, f/2.89 to 4.31

- lens: US7468841B2/embodiment-4
- source: US7468841B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.49 to 15.66
- f_number: 2.89 to 4.31
- half_field_deg: 34 to 12.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 8
elements and 3 aspheric surfaces. The focal length is 5.49 to 15.66 mm at f/2.89 to 4.31, with a
half field of 34 to 12.46 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 |
|---|---|---|---|---|---|
| 1 | 5.49 | 2.89 | 34 | 28 | 1.625 |
| 2 | 7.03 | 3.11 | 27.17 | 20.275 | 2.597 |
| 3 | 15.66 | 4.31 | 12.46 | 5.091 | 8.116 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 220.116 | 1.7 | 1.76802 / 46.6 | element 1 |
| 2 | 8.75 | 3 | air | asphere |
| 3 | 12.545 | 1.5 | 1.72825 / 28.3 | element 2 |
| 4 | 8.69 | 3 | 1.92286 / 20.9 | element 3 |
| 5 | 12.553 | d5 | air |  |
| 6 | 7.839 | 2.5 | 1.713 / 53.9 | element 4 |
| 7 | -89.977 | 1 | 1.84666 / 23.8 | element 5 |
| 8 | 17.156 | 1 | air |  |
| 9 | infinity | 1.072 | air | stop |
| 10 | 11.408 | 3 | 1.58913 / 61.3 | element 6, asphere |
| 11 | -91.089 | d11 | air |  |
| 12 | 22.489 | 1 | 1.63854 / 55.4 | element 7 |
| 13 | 5.839 | 4.225 | air |  |
| 14 | 8.711 | 2.18 | 1.48749 / 70.4 | element 8, asphere |
| 15 | -56.266 | 2.117 | air |  |
| 16 | infinity | 2.3 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.7 | air |  |
| 18 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 19 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.30402E-04 | -1.13744E-06 | 1.42352E-08 | -4.82316E-10 |
| 10 | 0 | -5.4954E-04 | -9.31411E-06 | 1.43193E-07 | -1.39597E-08 |
| 14 | 0 | -2.44021E-04 | 2.16086E-05 | -9.4657E-07 | 1.65544E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.49 | mm | 0.022 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 7.03 | mm | 0.0281 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 15.66 | mm | 0.0626 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
