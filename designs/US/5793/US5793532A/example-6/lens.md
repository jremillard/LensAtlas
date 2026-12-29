# Zoom lens, 5 elements, 25 to 60 mm, f/4.65 to 8.07

- lens: US5793532A/example-6
- source: US5793532A
- example: Example 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25 to 60
- f_number: 4.65 to 8.07
- half_field_deg: 33.9 to 16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 5 elements and 3
aspheric surfaces. The focal length is 25 to 60 mm at f/4.65 to 8.07, with a half field of 33.9 to
16 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 | d9 | d11 |
|---|---|---|---|---|---|---|---|
| 1 | 25 | 4.65 | 33.9 | 13.9674 | 0.6 | 22.1613 | 6.996918 |
| 2 | 38.7 | 6 | 23.85 | 8.9521 | 1.623 | 18.1107 | 21.819197 |
| 3 | 60 | 8.07 | 16 | 3.6942 | 2.8808 | 17.6041 | 39.227152 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.1567 | 1.32 | 1.72916 / 54.68 | element 1 |
| 2 | 12.3099 | d2 | air |  |
| 3 | 12.4512 | 4.3 | 1.60342 / 38.01 | element 2 |
| 4 | -44.7844 | 2.539 | air |  |
| 5 | -25.6832 | 1.25 | 1.80518 / 25.43 | element 3, asphere |
| 6 | 17.9963 | d6 | air |  |
| 7 | 20.8125 | 3.5 | 1.53172 / 48.91 | element 4 |
| 8 | -11.9738 | 0.8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -12.7788 | 1.8 | 1.72916 / 54.68 | element 5, asphere |
| 11 | -23.4571 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.4831E-04 | -7.9763E-08 | 1.8412E-09 | 2.3448E-10 |
| 8 | 0 | -6.1758E-06 | 7.8212E-07 | -8.104E-09 | 2.6741E-10 |
| 10 | 0 | -3.6116E-06 | -7.0161E-07 | 1.169E-08 | -6.7351E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25 | mm | 0.1 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 38.7 | mm | 0.155 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
