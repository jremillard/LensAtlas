# Zoom lens, 8 elements, 5.5 to 15.4 mm, f/2.84 to 4.03

- lens: US7468841B2/embodiment-1
- source: US7468841B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.5 to 15.4
- f_number: 2.84 to 4.03
- half_field_deg: 33.43 to 13.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 8
elements and 3 aspheric surfaces. The focal length is 5.5 to 15.4 mm at f/2.84 to 4.03, with a half
field of 33.43 to 13.12 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 5.5 | 2.84 | 33.43 | 22.771 | 1.914 | 2.94 |
| 2 | 7.72 | 3.11 | 25.09 | 13.469 | 2.163 | 5.066 |
| 3 | 15.4 | 4.03 | 13.12 | 1.941 | 3.348 | 11.624 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.812 | 0.55 | 1.8061 / 40.7 | element 1 |
| 2 | 7.738 | 3.752 | air | asphere |
| 3 | 241.733 | 1.274 | 1.7433 / 49.2 | element 2 |
| 4 | 10.925 | 2.243 | 1.80518 / 25.5 | element 3 |
| 5 | 54.912 | d5 | air |  |
| 6 | 18.364 | 2.217 | 1.72916 / 54.7 | element 4 |
| 7 | -14.861 | 0.45 | 1.90366 / 29.5 | element 5 |
| 8 | -36.692 | 1 | air |  |
| 9 | infinity | 1.716 | air | stop |
| 10 | 6.41 | 1.449 | 1.58913 / 61.3 | element 6, asphere |
| 11 | 20.266 | d11 | air |  |
| 12 | 11.379 | 0.555 | 1.80518 / 25.5 | element 7 |
| 13 | 4.729 | 6.013 | air |  |
| 14 | 8.829 | 1.657 | 1.48749 / 70.4 | element 8, asphere |
| 15 | -97.206 | d15 | air |  |
| 16 | infinity | 2.3 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.7 | air |  |
| 18 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 19 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.20866E-04 | -2.49428E-06 | 2.30481E-08 | -2.3179E-10 |
| 10 | 0 | -1.05604E-04 | -4.49991E-06 | 1.72248E-07 | -1.05206E-08 |
| 14 | 0 | -1.42896E-04 | 3.23388E-07 | -3.46717E-08 | 8.34113E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 7.72 | mm | 0.0309 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 15.4 | mm | 0.0616 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
