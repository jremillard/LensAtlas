# Zoom lens, 7 elements, 9 to 27 mm, f/2.8 to 4.069

- lens: US7057659B1/example-f
- source: US7057659B1
- example: Example F, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 27
- f_number: 2.8 to 4.069
- half_field_deg: 33.547 to 11.515
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup device and image pickup optical
system". It has 7 elements and one aspheric surface. The focal length is 9 to 27 mm at f/2.8 to
4.069, with a half field of 33.547 to 11.515 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d9 | d13 | d15 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 33.547 | 1 | 20.474 | 13.221 | 6.416 | 15.209 | 1.98754 |
| 2 | 15.59 | 3.03 | 19.731 | 13.349 | 8.125 | 9.796 | 6.356 | 18.694 | 1.987528 |
| 3 | 27 | 4.069 | 11.515 | 18.974 | 2.5 | 2 | 7.516 | 25.33 | 1.987447 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.5137 | 4.4 | 1.6968 / 55.53 | element 1 |
| 2 | 137.732 | d2 | air |  |
| 3 | 23.5602 | 1.6 | 1.6968 / 55.53 | element 2 |
| 4 | 12.0406 | 5.7412 | air |  |
| 5 | -54.8255 | 1.5 | 1.56384 / 60.7 | element 3 |
| 6 | 13.6238 | 3.8135 | air |  |
| 7 | 16.0196 | 2.2 | 1.84666 / 23.78 | element 4 |
| 8 | 23.3091 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 31.13 | 6.5179 | 1.7725 / 49.6 | element 5 |
| 11 | -15.0403 | 0.1939 | air |  |
| 12 | -13.3787 | 0.8893 | 1.84666 / 23.78 | element 6 |
| 13 | -65.057 | d13 | air |  |
| 14 | -2370.3961 | 4.3 | 1.49241 / 57.66 | element 7, asphere |
| 15 | -14.2694 | d15 | air |  |
| 16 | infinity | 1.14 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.81 | 1.54771 / 62.84 |  |
| 18 | infinity | 1 | air |  |
| 19 | infinity | 1 | 1.48749 / 70.23 |  |
| 20 | infinity | 1 | air |  |
| 21 | infinity | 0.8 | 1.51823 / 58.96 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -7.8946E-05 | 3.2441E-08 | -1.609E-09 | 1.6631E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | lens table of Example F in text.md |
| f_2 | focal length | position 2 | 15.59 | mm | 0.0624 | printed | lens table of Example F in text.md |
| f_3 | focal length | position 3 | 27 | mm | 0.108 | printed | lens table of Example F in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
