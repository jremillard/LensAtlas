# Zoom lens, 5 elements, 5.96 to 17.05 mm, f/3.16 to 5.39

- lens: US7405889B2/example-12
- source: US7405889B2
- example: Example 12, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.96 to 17.05
- f_number: 3.16 to 5.39
- half_field_deg: 32.16 to 11.945
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. and Olympus Corporation from the patent "Optical system and
imaging system incorporating it". It has 5 elements and 3 aspheric surfaces. The focal length is
5.96 to 17.05 mm at f/3.16 to 5.39, with a half field of 32.16 to 11.95 degrees. The table gives 3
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
| 1 | 5.96 | 3.16 | 32.16 | 12.66 | 8.94 |
| 2 | 10.09 | 3.98 | 19.82 | 5.55 | 12.66 |
| 3 | 17.05 | 5.39 | 11.945 | 1.37 | 18.93 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.691 | 1.2 | 1.80495 / 40.93 | element 1 |
| 2 | 4.362 | 2.33 | air | asphere |
| 3 | 8.294 | 1.62 | 1.84666 / 23.78 | element 2 |
| 4 | 16.326 | d4 | air |  |
| 5 | infinity | -0.26 | air | stop |
| 6 | 4.3 | 4.31 | 1.51742 / 52.43 | element 3, asphere |
| 7 | -5.152 | 1.2 | 1.8081 / 22.76 | element 4 |
| 8 | -20 | 0.95 | 1.51603 / 64.02 | element 5 |
| 9 | -24.338 | d9 | air | asphere |
| 10 | infinity | 0.76 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.704 | 2.0191E-04 | -1.9189E-07 | 1.2031E-08 | -7.4178E-10 |
| 6 | -3.112 | 4.54021E-03 | -8.58413E-05 | 2.62817E-06 | 2.91567E-07 |
| 9 | -10.67 | 2.43162E-03 | 3.02302E-04 | -2.43703E-05 | 3.51356E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.96 | mm | 0.0238 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 10.09 | mm | 0.0404 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 17.05 | mm | 0.0682 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
