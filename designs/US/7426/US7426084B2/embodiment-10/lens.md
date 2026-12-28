# Zoom lens, 10 elements, 5.74 to 32.95 mm, f/3.01 to 6.87

- lens: US7426084B2/embodiment-10
- source: US7426084B2
- example: Embodiment 10, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.74 to 32.95
- f_number: 3.01 to 6.87
- half_field_deg: 30.43 to 5.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system, lens
barrel, imaging device and camera". It has 10 elements and 3 aspheric surfaces. The focal length is
5.74 to 32.95 mm at f/3.01 to 6.87, with a half field of 30.43 to 5.57 degrees. The table gives 3
positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.74 | 3.01 | 30.43 | 0.8 | 22.523 | 3.989 | 5.253 | 1.106253 |
| 2 | 13.76 | 4.31 | 12.95 | 10.5 | 14.021 | 14.766 | 2.933 | 1.048853 |
| 3 | 32.95 | 6.87 | 5.57 | 14.012 | 1.4 | 28.645 | 1.722 | 1.125447 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.146 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 24.093 | 3.822 | 1.72916 / 54.7 | element 2 |
| 3 | 847.959 | d3 | air |  |
| 4 | 65.932 | 1 | 1.834 / 37.3 | element 3 |
| 5 | 8.435 | 3.723 | air |  |
| 6 | -70.264 | 11 | 1.58913 / 61.3 | element 4 |
| 7 | -101.023 | 0.328 | air |  |
| 8 | -40.497 | 0.8 | 1.8047 / 41 | element 5 |
| 9 | 23.976 | 0.792 | air | asphere |
| 10 | 26.632 | 2.3 | 1.84666 / 23.8 | element 6 |
| 11 | -46.328 | d11 | air |  |
| 12 | infinity | 0.9 | air | stop |
| 13 | 7.71 | 1.8 | 1.72916 / 54.7 | element 7 |
| 14 | 45.669 | 1.619 | air |  |
| 15 | 8.006 | 1.9 | 1.66547 / 55.2 | element 8, asphere |
| 16 | 28.942 | 0.7 | 1.84666 / 23.8 | element 9 |
| 17 | 4.869 | d17 | air |  |
| 18 | 10.544 | 1.756 | 1.66547 / 55.2 | element 10, asphere |
| 19 | 139.806 | d19 | air |  |
| 20 | infinity | 2.1 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -4.78E-05 | 8.51E-07 | -3.42E-08 | 5.39E-10 |
| 15 | 0 | -4.2E-04 | 1.41E-05 | -4.43E-06 | 2.49E-07 |
| 18 | 0 | 6.57E-05 | 9.97E-06 | -6.71E-07 | 1.7E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.74 | mm | 0.023 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 13.76 | mm | 0.055 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 32.95 | mm | 0.132 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
