# Zoom lens, 12 elements, 5.6 to 55.93 mm, f/2.89 to 3.79

- lens: US7426085B2/embodiment-7
- source: US7426085B2
- example: Embodiment 7, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.6 to 55.93
- f_number: 2.89 to 3.79
- half_field_deg: 29.75 to 3.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Lens barrel, imaging device
and camera". It has 12 elements and 3 aspheric surfaces. The focal length is 5.6 to 55.93 mm at
f/2.89 to 3.79, with a half field of 29.75 to 3.27 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.6 | 2.89 | 29.75 | 0.6 | 20.267 | 5.526 | 10.599 | 1.079937 |
| 2 | 17.78 | 3.78 | 10.2 | 12.574 | 7.84 | 8.652 | 19.899 | 1.059977 |
| 3 | 55.93 | 3.79 | 3.27 | 23.811 | 2.1 | 16.101 | 18.19 | 1.052797 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.244 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 25.6 | 4.6 | 1.497 / 81.61 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 33.555 | 3.466 | 1.7725 / 49.65 | element 3 |
| 5 | 88.232 | d5 | air |  |
| 6 | 88.232 | 0.65 | 1.834 / 37.35 | element 4 |
| 7 | 7.251 | 2.602 | air |  |
| 8 | infinity | 9 | 1.62299 / 58.11 |  |
| 9 | infinity | 0.756 | air |  |
| 10 | -17.065 | 0.8 | 1.6516 / 58.44 | element 5 |
| 11 | 21.795 | 0.65 | air |  |
| 12 | 202.579 | 1.9 | 2.0017 / 20.65 | element 6 |
| 13 | -27.925 | d13 | air | asphere |
| 14 | infinity | 1.8 | air | stop |
| 15 | 11.307 | 2.044 | 1.74993 / 45.37 | element 7, asphere |
| 16 | -208.237 | 2.797 | air |  |
| 17 | 10.178 | 1.778 | 1.6516 / 58.44 | element 8 |
| 18 | -111.193 | 0.622 | 1.80518 / 25.46 | element 9 |
| 19 | 6.726 | d19 | air |  |
| 20 | 11.582 | 1.8 | 1.5145 / 63.05 | element 10, asphere |
| 21 | 53.706 | d21 | air |  |
| 22 | 13.644 | 2.15 | 1.6968 / 55.48 | element 11 |
| 23 | -13.644 | 0.6 | 1.80518 / 25.46 | element 12 |
| 24 | -59.885 | 0.5 | air |  |
| 25 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 2.22313 | -7.05665E-05 | -1.97008E-07 | 1.70601E-09 | -1.1047E-09 |
| 15 | 0.33721 | -1.01046E-04 | 2.1424E-07 | -4.25979E-08 | 6.80283E-10 |
| 20 | 0.163894 | -8.99328E-05 | 4.44281E-07 | -1.57646E-08 | -7.6351E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 17.78 | mm | 0.0711 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 55.93 | mm | 0.224 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
