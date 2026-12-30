# Zoom lens, 11 elements, 30.9 to 147.8616 mm, f/4.24 to 11

- lens: US5748383A/embodiment-3
- source: US5748383A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.9 to 147.8616
- f_number: 4.24 to 11
- half_field_deg: 35.75 to 8.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 11
elements and 2 aspheric surfaces. The focal length is 30.9 to 147.8616 mm at f/4.24 to 11, with a
half field of 35.75 to 8.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d11 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 30.9 | 4.24 | 35.75 | 1.3333 | 7.088 | 3.4753 | 18.2872 | 8.387233 |
| 2 | 60.5245 | 6.54 | 18.99 | 11.8161 | 3.7091 | 4.1343 | 10.5172 | 27.878261 |
| 3 | 147.8616 | 11 | 8.14 | 27.0135 | 1.8181 | 5.212 | 1.8181 | 72.210477 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.8404 | 4.8483 | 1.48749 / 70.45 | element 1 |
| 2 | -63.1155 | 1.3333 | 1.84666 / 23.83 | element 2 |
| 3 | -137.3831 | d3 | air |  |
| 4 | -103.5869 | 0.9697 | 1.835 / 42.97 | element 3 |
| 5 | 14.5802 | 3.3938 | air |  |
| 6 | 18.4802 | 3.9999 | 1.71736 / 29.5 | element 4 |
| 7 | -24.2667 | 0.9697 | 1.835 / 42.97 | element 5 |
| 8 | 83.2334 | d8 | air |  |
| 9 | 64.955 | 1.8181 | 1.6228 / 56.93 | element 6 |
| 10 | -34.6927 | 1.2121 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -13.4676 | 2.1817 | 1.54814 / 45.83 | element 7 |
| 13 | -11.9707 | 0.9697 | 1.84666 / 23.83 | element 8 |
| 14 | -24.7756 | 0.1212 | air |  |
| 15 | 76.3364 | 3.0302 | 1.56384 / 60.82 | element 9 |
| 16 | -13.526 | d16 | air | asphere |
| 17 | -55.5207 | 2.909 | 1.58518 / 30.24 | element 10, asphere |
| 18 | -24.1618 | 4.4847 | air |  |
| 19 | -13.7967 | 1.4545 | 1.7725 / 49.61 | element 11 |
| 20 | -304.482 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | -0.279 | 4.21055E-05 | 8.4046E-08 | 1.49447E-09 | -1.65128E-11 |
| 17 | 0 | 2.3457E-05 | 1.00537E-07 | -9.75877E-10 | 7.45322E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.9 | mm | 0.124 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 60.5245 | mm | 0.242 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 147.8616 | mm | 0.591 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprints corrected: the radius of surface 16 is printed as -15.5260 and taken as -13.5260, the
  radius of surface 7 is printed as -24.6667 and taken as -24.2667. With both changes the printed
  focal lengths, the printed image distances (8.3893, 27.8860 and 72.2504) and the printed focal
  lengths of the parts of the second group (39.2894 and -27.0552) follow.
- F-number and field: the patent prints a fourth position (109.06 mm, F/9.27) without its spaces.
  The field 8.14 degrees belongs to the longest focal length.
