# Zoom lens, 5 elements, 5.95 to 17.05 mm, f/3.15 to 5.39

- lens: US7405889B2/example-10
- source: US7405889B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.95 to 17.05
- f_number: 3.15 to 5.39
- half_field_deg: 32.2 to 11.94
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. and Olympus Corporation from the patent "Optical system and
imaging system incorporating it". It has 5 elements and 3 aspheric surfaces. The focal length is
5.95 to 17.05 mm at f/3.15 to 5.39, with a half field of 32.2 to 11.94 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 5.95 | 3.15 | 32.2 | 12.66 | 8.94 |
| 2 | 10.08 | 3.98 | 19.835 | 5.55 | 12.65 |
| 3 | 17.05 | 5.39 | 11.94 | 1.37 | 18.91 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.691 | 1.2 | 1.80495 / 40.93 | element 1 |
| 2 | 4.362 | 2.33 | air | asphere |
| 3 | 8.294 | 1.62 | 1.84666 / 23.78 | element 2 |
| 4 | 16.326 | d4 | air |  |
| 5 | infinity | -0.26 | air | stop |
| 6 | 4.607 | 4.24 | 1.51603 / 64.02 | element 3, asphere |
| 7 | infinity | 1.1 | 1.8081 / 22.76 | element 4 |
| 8 | 9.612 | 1.13 | 1.51603 / 64.02 | element 5 |
| 9 | -26.572 | d9 | air | asphere |
| 10 | infinity | 0.76 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.704 | 2.0191E-04 | -1.9189E-07 | 1.2031E-08 | -7.4178E-10 |
| 6 | -3.131 | 3.37249E-03 | -4.66743E-05 | -3.92163E-06 | 4.65697E-07 |
| 9 | -10.671 | 2.0846E-03 | 3.53565E-04 | -5.49632E-05 | 6.3851E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.95 | mm | 0.0238 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 10.08 | mm | 0.0403 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 17.05 | mm | 0.0682 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
