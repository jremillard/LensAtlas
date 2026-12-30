# Zoom lens, 5 elements, 5.92 to 11.5 mm, f/3.58 to 5

- lens: US7405889B2/example-2
- source: US7405889B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.92 to 11.5
- f_number: 3.58 to 5
- half_field_deg: 32.2 to 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. and Olympus Corporation from the patent "Optical system and
imaging system incorporating it". It has 5 elements and 3 aspheric surfaces. The focal length is
5.92 to 11.5 mm at f/3.58 to 5, with a half field of 32.2 to 17.4 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 5.92 | 3.58 | 32.2 | 6.6 | 6.76 | 1.23 |
| 2 | 8.2 | 4.16 | 24 | 3.56 | 8.69 | 1.22 |
| 3 | 11.5 | 5 | 17.4 | 1.3 | 11.46 | 1.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.097 | 1.2 | 1.8061 / 40.74 | element 1 |
| 2 | 3.332 | 1.6 | air | asphere |
| 3 | 6.133 | 1.7 | 1.84666 / 23.78 | element 2 |
| 4 | 13.488 | d4 | air |  |
| 5 | infinity | -0.2 | air | stop |
| 6 | 4.379 | 1.8 | 1.7433 / 49.33 | element 3, asphere |
| 7 | 50 | 0.84 | 1.80518 / 25.42 | element 4 |
| 8 | 4.563 | 2.76 | 1.48749 / 70.44 | element 5 |
| 9 | -15.315 | d9 | air | asphere |
| 10 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -3.146 | 8.64879E-03 | -5.82477E-04 | 4.16275E-05 | -1.3738E-06 |
| 6 | -3.878 | 5.28562E-03 | -3.13553E-04 | 3.29362E-05 | -2.13641E-06 |
| 9 | 0 | 4.42791E-03 | -4.55843E-05 | 1.14056E-04 | -6.29055E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.92 | mm | 0.0237 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 8.2 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 11.5 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
