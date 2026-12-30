# Zoom lens, 11 elements, 16.146 to 53.85 mm, f/3.62 to 5.67

- lens: US8982474B2/example-3
- source: US8982474B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.146 to 53.85
- f_number: 3.62 to 5.67
- half_field_deg: 42.8 to 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens and information device". It has 11
elements and 6 aspheric surfaces. The focal length is 16.146 to 53.85 mm at f/3.62 to 5.67, with a
half field of 42.8 to 14.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d17 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.146 | 3.62 | 42.8 | 0.44 | 2.87666 | 19.29016 | 6.18178 | 18.11816 | 9.764077 |
| 2 | 29.487 | 4.59 | 25.6 | 8.87257 | 3.12901 | 8.43762 | 3.32394 | 30.39738 | 9.763766 |
| 3 | 53.85 | 5.67 | 14.5 | 22.67111 | 4.33617 | 2.59994 | 1.65001 | 42.55296 | 9.763296 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.83622 | 1.3 | 1.84666 / 23.78 | element 1 |
| 2 | 30.32788 | 5.8025 | 1.7725 / 49.6 | element 2 |
| 3 | 152.20233 | d3 | air |  |
| 4 | 55.56877 | 0.97009 | 2.001 / 29.13 | element 3 |
| 5 | 10.8511 | 6.67902 | air |  |
| 6 | -40.92454 | 0.8 | 1.7703 / 47.4 | element 4, asphere |
| 7 | 36.32245 | 0.65885 | air | asphere |
| 8 | 30.89732 | 4.44422 | 1.84666 / 23.78 | element 5 |
| 9 | -26.99833 | d9 | air |  |
| 10 | -24.45877 | 0.8 | 1.6485 / 53.02 | element 6 |
| 11 | -103.58339 | d11 | air |  |
| 12 | infinity | 1.45008 | air | stop |
| 13 | 16.52481 | 5.35383 | 1.51633 / 64.06 | element 7, asphere |
| 14 | -25.99633 | 0.1 | air | asphere |
| 15 | 23.78029 | 3.61747 | 1.51742 / 52.43 | element 8 |
| 16 | -22.01894 | 1.45 | 1.834 / 37.16 | element 9 |
| 17 | 17.55937 | d17 | air |  |
| 18 | 19.8852 | 5.3 | 1.58913 / 61.15 | element 10, asphere |
| 19 | -22.74438 | 0.1 | air | asphere |
| 20 | 53.58387 | 0.8 | 1.90366 / 31.32 | element 11 |
| 21 | 18.67841 | d21 | air |  |
| 22 | infinity | 0.7 | 1.5377 / 66.6 |  |
| 23 | infinity | 1.5 | air |  |
| 24 | infinity | 0.7 | 1.5 / 64 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -8.18151E-06 | -2.01833E-07 | 2.53333E-09 | -1.29107E-11 |
| 7 | 0 | -3.23283E-05 | -1.88341E-07 | 1.96755E-09 | -1.43273E-11 |
| 13 | 0 | -3.22004E-05 | -9.60992E-07 | 1.55589E-08 | -2.82657E-10 |
| 14 | 0 | 3.53815E-06 | -8.66214E-07 | 1.17377E-08 | -2.24402E-10 |
| 18 | -1.27337 | -1.58768E-05 | -1.86624E-07 | 6.94712E-10 | -5.97184E-12 |
| 19 | 0 | 3.3164E-05 | -1.06067E-07 | -6.29723E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.146 | mm | 0.0646 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.76405 | mm | 0.0391 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 29.487 | mm | 0.118 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 9.76371 | mm | 0.0391 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 53.85 | mm | 0.215 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 9.76319 | mm | 0.0391 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
