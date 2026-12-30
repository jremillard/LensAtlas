# Zoom lens, 4 elements, 5.484 to 16.5 mm, f/2.84 to 4.76

- lens: US7212242B2/example-12
- source: US7212242B2
- example: Example 12, in text.md
- type: zoom lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.484 to 16.5
- f_number: 2.84 to 4.76
- half_field_deg: 31.2 to 11.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic image pickup system". It has 4
elements and 8 aspheric surfaces. The focal length is 5.484 to 16.5 mm at f/2.84 to 4.76, with a
half field of 31.2 to 11.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 5.484 | 2.84 | 31.2 | 19.39 | 6.84 |
| 2 | 9.438 | 3.53 | 19.4 | 9.05 | 9.9 |
| 3 | 16.5 | 4.76 | 11.4 | 2.9 | 15.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -285.835 | 1.2 | 1.883 / 40.76 | element 1, asphere |
| 2 | 5.867 | 1.82 | air | asphere |
| 3 | 8.501 | 1.9 | 1.84666 / 23.78 | element 2, asphere |
| 4 | 22.434 | d4 | air | asphere |
| 5 | infinity | -0.85 | air | stop |
| 6 | 4.202 | 3.05 | 1.497 / 81.54 | element 3, asphere |
| 7 | -16.394 | 0.1 | air | asphere |
| 8 | -59.287 | 0.8 | 1.84666 / 23.78 | element 4, asphere |
| 9 | 17.675 | 1.2 | air | asphere |
| 10 | infinity | d10 | air |  |
| 11 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 12 | infinity | 0.8 | air |  |
| 13 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 14 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 7.7001E-04 | -1.156894E-05 | 9.34888E-08 |
| 2 | 0 | -1.5782E-04 | 5.8459E-05 | -2.50813E-06 |
| 3 | 0 | -9.83337E-04 | 4.53271E-05 | -5.50922E-07 |
| 4 | 0 | -3.78733E-04 | -7.08997E-06 | 1.63277E-07 |
| 6 | 0 | -1.13708E-03 | -3.62429E-05 | -1.26007E-05 |
| 7 | 0 | 1.50876E-03 | -4.75141E-04 | 2.46413E-05 |
| 8 | 0 | 7.8632E-03 | -4.05987E-04 | 2.42457E-05 |
| 9 | 0 | 9.22752E-03 | 9.75655E-05 | 3.39493E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.484 | mm | 0.0219 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 9.438 | mm | 0.0378 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 16.5 | mm | 0.066 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
