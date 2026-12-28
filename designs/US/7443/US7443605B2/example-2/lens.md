# Zoom lens, 8 elements, 5.8 to 31.01 mm, f/2.85 to 4.72

- lens: US7443605B2/example-2
- source: US7443605B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 31.01
- f_number: 2.85 to 4.72
- half_field_deg: 32.7 to 6.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens, imaging device,
and camera having imaging device". It has 8 elements and 4 aspheric surfaces. The focal length is
5.8 to 31.01 mm at f/2.85 to 4.72, with a half field of 32.7 to 6.55 degrees. The table gives 3
positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.8 | 2.85 | 32.7 | 0.8 | 25.106 | 5.468 | 3.754 | 1.103299 |
| 2 | 13.41 | 3.53 | 14.75 | 8.952 | 9.465 | 9.582 | 5.753 | 1.097554 |
| 3 | 31.01 | 4.72 | 6.55 | 16.78 | 1.4 | 21.976 | 7.115 | 1.103721 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.278 | 3 | 1.72916 / 54.68 | element 1 |
| 2 | 754.291 | d2 | air |  |
| 3 | 46.805 | 1 | 1.8061 / 33.27 | element 2 |
| 4 | 8.118 | 4.5 | air |  |
| 5 | -55.046 | 0.8 | 1.665564 / 54.76 | element 3, asphere |
| 6 | 13.508 | 0.711 | air | asphere |
| 7 | 15.356 | 2.3 | 1.846664 / 23.78 | element 4 |
| 8 | 402.328 | d8 | air |  |
| 9 | infinity | 0.9 | air | stop |
| 10 | 7.736 | 1.8 | 1.72916 / 54.68 | element 5 |
| 11 | 386.549 | 1.646 | air |  |
| 12 | 11.044 | 1.9 | 1.665564 / 54.76 | element 6, asphere |
| 13 | -165.351 | 0.7 | 1.846664 / 23.78 | element 7 |
| 14 | 6.144 | d14 | air |  |
| 15 | 14.506 | 2.15 | 1.804313 / 40.87 | element 8, asphere |
| 16 | -685.647 | d16 | air |  |
| 17 | infinity | 2.1 | 1.516798 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -3.18173E-04 | 9.58115E-06 | -1.23182E-07 | 4.24893E-10 |
| 6 | 0 | -3.88362E-04 | 1.16588E-05 | -1.78053E-07 | 8.8533E-10 |
| 12 | 0 | -5.12135E-04 | -1.12598E-05 | -4.40495E-07 | 2.26134E-08 |
| 15 | 0 | -3.11346E-05 | 1.56086E-06 | -5.83724E-08 | 7.40097E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 13.41 | mm | 0.0536 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 31.01 | mm | 0.124 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
