# Zoom lens, 11 elements, 4.81 to 58.18 mm, f/2.88 to 4.97

- lens: US8411370B2/embodiment-4
- source: US8411370B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.81 to 58.18
- f_number: 2.88 to 4.97
- half_field_deg: 40.46 to 3.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 11
elements and 6 aspheric surfaces. The focal length is 4.81 to 58.18 mm at f/2.88 to 4.97, with a
half field of 40.46 to 3.73 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 4.81 | 2.88 | 40.46 | 0.35 | 11.4 | 5.132 | 5.143 |
| 2 | 16.51 | 3.82 | 13.1 | 10.674 | 3.55 | 8.251 | 10.122 |
| 3 | 58.18 | 4.97 | 3.73 | 19.6 | 0.4 | 20.563 | 5.213 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.073 | 0.7 | 1.92286 / 20.88 | element 1 |
| 2 | 28.018 | 2.398 | 1.59282 / 68.624 | element 2 |
| 3 | -500 | 0.15 | air |  |
| 4 | 22.134 | 2.002 | 1.72916 / 54.674 | element 3 |
| 5 | 63.245 | d5 | air |  |
| 6 | 1000 | 0.4 | 1.8208 / 42.706 | element 4, asphere |
| 7 | 5.502 | 2.444 | air | asphere |
| 8 | -22.051 | 0.45 | 1.7725 / 49.624 | element 5 |
| 9 | 9.913 | 0.2 | air |  |
| 10 | 8.13 | 1.32 | 2.0017 / 19.324 | element 6, asphere |
| 11 | 26.075 | d11 | air | asphere |
| 12 | infinity | 0 | air | stop in the patent, stop |
| 13 | 5.5 | 2.3 | 1.73077 / 40.501 | element 7, asphere |
| 14 | 14.257 | 1.2 | 1.92286 / 20.88 | element 8 |
| 15 | 5.486 | 0.332 | air |  |
| 16 | 11.781 | 1.45 | 1.618 / 63.39 | element 9 |
| 17 | -11.781 | d17 | air |  |
| 18 | 14 | 2.75 | 1.59201 / 67.023 | element 10, asphere |
| 19 | -11.593 | 0.403 | 1.834 / 37.345 | element 11 |
| 20 | -35.51 | d20 | air |  |
| 21 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0.0187205 | 1.55504E-03 | -7.29196E-05 | 1.28058E-06 | -8.31451E-09 |
| 7 | 0 | 1.30772E-03 | 2.8629E-05 | 2.31795E-06 | -2.93456E-07 |
| 10 | 1.73116 | -1.97692E-03 | 9.62052E-05 | -4.82959E-06 | 0 |
| 11 | 0 | -1.27685E-03 | 7.6171E-05 | -4.13526E-06 | 6.38951E-08 |
| 13 | 0 | -5.18358E-04 | -2.58894E-06 | -4.16072E-07 | 0 |
| 18 | 0 | -1.8297E-05 | 4.13564E-06 | -1.76244E-07 | 3.16433E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.81 | mm | 0.0192 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 16.51 | mm | 0.066 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 58.18 | mm | 0.233 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
