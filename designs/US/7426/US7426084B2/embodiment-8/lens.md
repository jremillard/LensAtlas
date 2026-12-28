# Zoom lens, 10 elements, 5.75 to 44.96 mm, f/2.9 to 6.99

- lens: US7426084B2/embodiment-8
- source: US7426084B2
- example: Embodiment 8, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.75 to 44.96
- f_number: 2.9 to 6.99
- half_field_deg: 30.35 to 3.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system, lens
barrel, imaging device and camera". It has 10 elements and 3 aspheric surfaces. The focal length is
5.75 to 44.96 mm at f/2.9 to 6.99, with a half field of 30.35 to 3.99 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d3 | d10 | d16 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.75 | 2.9 | 30.35 | 0.8 | 27 | 1 | 5.205 | 1.095053 |
| 2 | 16 | 4.54 | 11.89 | 8.731 | 11.943 | 17.531 | 3.688 | 1.084814 |
| 3 | 44.96 | 6.99 | 3.99 | 16 | 1.4 | 31.567 | 0.334 | 1.124233 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.527 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 19.21 | 4.852 | 1.72916 / 54.7 | element 2 |
| 3 | -2048.605 | d3 | air |  |
| 4 | 82.35 | 1 | 1.834 / 37.3 | element 3 |
| 5 | 7.653 | 4.047 | air |  |
| 6 | infinity | 11 | 1.84666 / 23.8 |  |
| 7 | infinity | 0.135 | air |  |
| 8 | -64.776 | 0.8 | 1.8047 / 41 | element 4, asphere |
| 9 | 50.007 | 2.66 | 1.84666 / 23.8 | element 5 |
| 10 | -39.632 | d10 | air |  |
| 11 | infinity | 0.9 | air | stop |
| 12 | 7.092 | 1.8 | 1.72916 / 54.7 | element 6 |
| 13 | 22.978 | 1.619 | air |  |
| 14 | 9.166 | 1.9 | 1.66547 / 55.2 | element 7, asphere |
| 15 | 11.908 | 0.7 | 1.84666 / 23.8 | element 8 |
| 16 | 5.08 | d16 | air |  |
| 17 | 8.796 | 2.906 | 1.66547 / 55.2 | element 9, asphere |
| 18 | -13.268 | 0.8 | 1.7552 / 27.5 | element 10 |
| 19 | 57.7 | d19 | air |  |
| 20 | infinity | 2.1 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 7.58E-05 | -2.34E-07 | 1.75E-08 | -7.34E-11 |
| 14 | 0 | -4.02E-04 | -2.8E-05 | 2.61E-06 | -1.29E-07 |
| 17 | 0 | 8.91E-05 | 1.14E-06 | -6.3E-08 | 1.64E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.75 | mm | 0.023 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 44.96 | mm | 0.18 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
