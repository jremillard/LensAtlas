# Zoom lens, 9 elements, 6.44 to 45.47 mm, f/2.84 to 4.97

- lens: US7630142B2/example-3
- source: US7630142B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.44 to 45.47
- f_number: 2.84 to 4.97
- half_field_deg: 30.995 to 4.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Bent type zoom optical system and imaging
system using the same". It has 9 elements and 7 aspheric surfaces. The focal length is 6.44 to 45.47
mm at f/2.84 to 4.97. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 6.44 | 2.84 | 30.995 | 1 | 17.52 | 4.53 | 6.66 |
| 2 | 16.98 | 3.87 | 11.615 | 7.34 | 5.83 | 16.41 | 6.48 |
| 3 | 45.47 | 4.97 | 4.43 | 15.05 | 0.5 | 25.68 | 2.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 244.854 | 1.15 | 1.92286 / 20.88 | element 1 |
| 2 | 38.88 | 0.1 | air |  |
| 3 | 21.3 | 3.39 | 1.7433 / 49.33 | element 2 |
| 4 | -51.449 | d4 | air | asphere |
| 5 | -21.64 | 0.9 | 1.8061 / 40.92 | element 3, asphere |
| 6 | 7.06 | 1.76 | air | asphere |
| 7 | 11.751 | 2.05 | 1.92286 / 20.88 | element 4 |
| 8 | 24.727 | 0.5 | air |  |
| 9 | infinity | 10.2 | air |  |
| 10 | infinity | d10 | air |  |
| 11 | infinity | 0.4 | air | stop |
| 12 | 10.274 | 2.8 | 1.58313 / 59.46 | element 5, asphere |
| 13 | -29.469 | 0.16 | air | asphere |
| 14 | 9.245 | 3.83 | 1.48749 / 70.23 | element 6 |
| 15 | -52.56 | 0.26 | air |  |
| 16 | 199.572 | 0.55 | 1.834 / 37.16 | element 7 |
| 17 | 6.042 | d17 | air |  |
| 18 | -17.085 | 0.65 | 1.84666 / 23.78 | element 8 |
| 19 | 26.75 | 0.1 | air |  |
| 20 | 10.841 | 3.14 | 1.6935 / 53.2 | element 9, asphere |
| 21 | -10.117 | d21 | air | asphere |
| 22 | infinity | 1 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 2.44242E-05 | -3.45144E-08 | 0 | 0 |
| 5 | 0 | 2.0168E-04 | -2.64128E-06 | 8.65607E-09 | 1.18229E-10 |
| 6 | 0 | -2.01118E-04 | -1.22817E-06 | -1.43653E-07 | -7.10098E-10 |
| 12 | 0 | -7.0131E-05 | -2.52348E-06 | 1.89707E-07 | 0 |
| 13 | 0 | 1.2803E-04 | -1.47197E-06 | 2.01652E-07 | 0 |
| 20 | 0 | 5.17251E-05 | -2.00697E-05 | 7.68022E-07 | 0 |
| 21 | 0 | 5.71194E-04 | -1.22472E-05 | -1.28119E-07 | 2.46792E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.44 | mm | 0.0258 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 16.98 | mm | 0.0679 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 45.47 | mm | 0.182 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
