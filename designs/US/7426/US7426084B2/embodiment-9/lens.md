# Zoom lens, 9 elements, 5.73 to 22.85 mm, f/3.2 to 6.47

- lens: US7426084B2/embodiment-9
- source: US7426084B2
- example: Embodiment 9, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.73 to 22.85
- f_number: 3.2 to 6.47
- half_field_deg: 30.42 to 7.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system, lens
barrel, imaging device and camera". It has 9 elements and 3 aspheric surfaces. The focal length is
5.73 to 22.85 mm at f/3.2 to 6.47, with a half field of 30.42 to 7.93 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d10 | d16 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.73 | 3.2 | 30.42 | 0.8 | 18.44 | 6.38 | 4.13 | 1.1148 |
| 2 | 13.76 | 4.86 | 12.98 | 9.5 | 8.755 | 18.235 | 1.835 | 1.063968 |
| 3 | 22.85 | 6.47 | 7.93 | 11.33 | 1.4 | 26.82 | 0.781 | 1.112015 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.527 | 3.22 | 1.72916 / 54.7 | element 1 |
| 2 | 906.538 | d2 | air |  |
| 3 | 37.78 | 1 | 1.834 / 37.3 | element 2 |
| 4 | 7.193 | 4.68 | air |  |
| 5 | infinity | 11 | 1.58913 / 61.3 |  |
| 6 | infinity | 1.05 | air |  |
| 7 | -21.97 | 0.8 | 1.8047 / 41 | element 3 |
| 8 | 31.346 | 0.79 | air | asphere |
| 9 | 93.774 | 2.3 | 1.84666 / 23.8 | element 4 |
| 10 | -17.204 | d10 | air |  |
| 11 | infinity | 0.9 | air | stop |
| 12 | 8.134 | 1.8 | 1.72916 / 54.7 | element 5 |
| 13 | 73.79 | 1.62 | air |  |
| 14 | 8.668 | 1.9 | 1.66547 / 55.2 | element 6, asphere |
| 15 | -105.445 | 0.7 | 1.84666 / 23.8 | element 7 |
| 16 | 5.355 | d16 | air |  |
| 17 | 12.625 | 1.35 | 1.66547 / 55.2 | element 8, asphere |
| 18 | 22.184 | 1.55 | 1.7552 / 27.5 | element 9 |
| 19 | -75.17 | d19 | air |  |
| 20 | infinity | 2.1 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -9.49E-05 | -1.73E-06 | 1.36E-07 | -3.68E-09 |
| 14 | 0 | -3E-04 | -6.37E-06 | -1E-06 | 9.39E-08 |
| 17 | 0 | 1.94E-05 | 6.71E-06 | -3.42E-07 | 6.21E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.73 | mm | 0.0229 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 13.76 | mm | 0.055 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 22.85 | mm | 0.0914 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
