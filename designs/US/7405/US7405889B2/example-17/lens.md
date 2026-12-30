# Zoom lens, 6 elements, 5.91 to 17.04 mm, f/3.13 to 5.39

- lens: US7405889B2/example-17
- source: US7405889B2
- example: Example 17, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.91 to 17.04
- f_number: 3.13 to 5.39
- half_field_deg: 32.4 to 11.945
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. and Olympus Corporation from the patent "Optical system and
imaging system incorporating it". It has 6 elements and 3 aspheric surfaces. The focal length is
5.91 to 17.04 mm at f/3.13 to 5.39, with a half field of 32.4 to 11.95 degrees. The table gives 3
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
| 1 | 5.91 | 3.13 | 32.4 | 12.66 | 6.05 |
| 2 | 10.03 | 3.96 | 19.92 | 5.55 | 9.75 |
| 3 | 17.04 | 5.39 | 11.945 | 1.37 | 16.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.691 | 1.2 | 1.80495 / 40.93 | element 1 |
| 2 | 4.362 | 2.33 | air | asphere |
| 3 | 8.294 | 1.62 | 1.84666 / 23.78 | element 2 |
| 4 | 16.326 | d4 | air |  |
| 5 | infinity | -0.26 | air | stop |
| 6 | 4.526 | 4.2 | 1.51603 / 64.02 | element 3, asphere |
| 7 | 92.786 | 1.05 | 1.8081 / 22.76 | element 4 |
| 8 | 8.55 | 1.08 | 1.51603 / 64.02 | element 5 |
| 9 | -30.01 | d9 | air | asphere |
| 10 | 110.638 | 0.76 | 1.497 / 81.54 | element 6 |
| 11 | 123.617 | 2.26 | air |  |
| 12 | infinity | 0.76 | 1.54771 / 62.84 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.704 | 2.0191E-04 | -1.9189E-07 | 1.2031E-08 | -7.4178E-10 |
| 6 | -3.131 | 3.54289E-03 | -4.52245E-05 | -4.77798E-06 | 5.17175E-07 |
| 9 | -10.671 | 2.18272E-03 | 4.27937E-04 | -6.90882E-05 | 7.84657E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.91 | mm | 0.0236 | printed | lens table of Example 17 in text.md |
| f_2 | focal length | position 2 | 10.03 | mm | 0.0401 | printed | lens table of Example 17 in text.md |
| f_3 | focal length | position 3 | 17.04 | mm | 0.0682 | printed | lens table of Example 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
