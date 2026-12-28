# Zoom lens, 11 elements, 6.102 to 22.702 mm, f/3.63 to 4.77

- lens: US8089702B2/embodiment-1
- source: US8089702B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.102 to 22.702
- f_number: 3.63 to 4.77
- half_field_deg: 33.62 to 9.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 11
elements and 7 aspheric surfaces. The focal length is 6.102 to 22.702 mm at f/3.63 to 4.77, with a
half field of 33.62 to 9.37 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 6.102 | 3.63 | 33.625 | 0.397 | 6.604 | 7.483 | 1.333 |
| 2 | 10.493 | 3.8 | 19.902 | 3.712 | 3.289 | 4.821 | 3.995 |
| 3 | 22.702 | 4.77 | 9.374 | 6.602 | 0.4 | 0.602 | 8.214 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.254 | 0.75 | 1.92286 / 20.9 | element 1 |
| 2 | 10.891 | 1.55 | air |  |
| 3 | infinity | 8.1 | 1.90366 / 42.984 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 10.732 | 2.271 | 1.6935 / 53.2 | element 2, asphere |
| 6 | -21.26 | d6 | air | asphere |
| 7 | 1012.476 | 0.6 | 1.85135 / 40.1 | element 3, asphere |
| 8 | 6.033 | 0.775 | air | asphere |
| 9 | -41.199 | 0.43 | 1.883 / 40.8 | element 4 |
| 10 | 6.662 | 1.486 | 1.84666 / 23.8 | element 5 |
| 11 | -12.712 | 0.319 | air |  |
| 12 | -6.765 | 0.43 | 1.883 / 40.8 | element 6 |
| 13 | -74.846 | d13 | air |  |
| 14 | 13.03 | 1.417 | 1.58313 / 59.5 | element 7, asphere |
| 15 | -12.975 | 0.2 | air | asphere |
| 16 | infinity | 1.5 | air | stop |
| 17 | infinity | d17 | air |  |
| 18 | 12.176 | 2.799 | 1.58313 / 59.5 | element 8, asphere |
| 19 | -6.121 | 0.43 | 1.71736 / 29.5 | element 9 |
| 20 | -11.911 | d20 | air |  |
| 21 | 16.907 | 0.43 | 2.00069 / 25.5 | element 10 |
| 22 | 5.753 | 1.66 | air |  |
| 23 | 8.669 | 1.698 | 1.48749 / 70.4 | element 11 |
| 24 | -162.408 | 6.252 | air |  |
| 25 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 26 | infinity | 3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.508 | -7.159E-05 | -1.206E-07 | 2.892E-08 | -2.253E-09 |
| 6 | -0.149 | 2.392E-05 | 7.46E-07 | -1.927E-08 | -1.211E-09 |
| 7 | 0 | 1.861E-04 | 4.409E-06 | 1.553E-07 | -7.47E-10 |
| 8 | 0 | -3.101E-04 | 9.557E-06 | -4.037E-07 | 1.495E-07 |
| 14 | -2.296 | -1.136E-04 | 6.949E-06 | 6.68E-07 | 2.631E-08 |
| 15 | -0.767 | 5.28E-05 | 5.89E-06 | 5.722E-07 | 3.392E-08 |
| 18 | 0 | -2.198E-04 | 5.181E-06 | -4.126E-07 | 1.731E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.102 | mm | 0.0244 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.493 | mm | 0.042 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 22.702 | mm | 0.0908 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, stop.
