# Zoom lens, 11 elements, 6.40915 to 62.69793 mm, f/2.8208 to 3.6062

- lens: US6829101B2/example-3
- source: US6829101B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.40915 to 62.69793
- f_number: 2.8208 to 3.6062
- half_field_deg: 30.3 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and image pickup apparatus". It has
11 elements and 3 aspheric surfaces. The focal length is 6.40915 to 62.69793 mm at f/2.8208 to
3.6062, with a half field of 30.3 to 3.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.40915 | 2.8208 | 30.3 | 0.85 | 23.58986 | 5.09982 | 4.21061 | 4.87978 |
| 2 | 19.8953 | 3.498 | 10.3 | 12.96298 | 11.47702 | 1.00367 | 5.42628 | 7.76015 |
| 3 | 62.69793 | 3.6062 | 3.3 | 22.2392 | 2.2 | 0.8 | 10.93454 | 2.45592 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.031 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 29.3095 | 6.7 | 1.48749 / 70.23 | element 2 |
| 3 | -290.1414 | 0.1 | air |  |
| 4 | 25.4602 | 4.1 | 1.618 / 63.33 | element 3 |
| 5 | 80.9817 | d5 | air |  |
| 6 | 89.318 | 1.1 | 1.883 / 40.76 | element 4 |
| 7 | 8.1133 | 4.3 | air |  |
| 8 | -20.1431 | 0.85 | 1.51742 / 52.43 | element 5 |
| 9 | 10.5087 | 3.2 | 1.84666 / 23.78 | element 6 |
| 10 | 82.7409 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 7.2892 | 3 | 1.58913 / 61.15 | element 7, asphere |
| 13 | -13.1265 | 0.7 | 1.801 / 34.97 | element 8 |
| 14 | -23.1377 | 0.15 | air |  |
| 15 | 7.8765 | 2.2 | 1.497 / 81.54 | element 9 |
| 16 | -63.5402 | 0.7 | 1.834 / 37.16 | element 10 |
| 17 | 4.7903 | d17 | air |  |
| 18 | 12.378 | 2.7 | 1.58913 / 61.15 | element 11, asphere |
| 19 | -35.0895 | d19 | air | asphere |
| 20 | infinity | 1.2 | 1.51633 / 64.14 |  |
| 21 | infinity | 1.1 | 1.54771 / 62.84 |  |
| 22 | infinity | 0.8 | air |  |
| 23 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 24 | infinity | 1.2005 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.9581 | 6.6273E-05 | 8.7196E-08 | 9.1629E-09 | 0 |
| 18 | 0.0024 | -2.8817E-04 | -2.2988E-06 | 7.3987E-08 | -1.0293E-08 |
| 19 | 29.8553 | -2.5748E-04 | -6.0606E-06 | 2.7124E-07 | -9.3226E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.40915 | mm | 0.0256 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 19.8953 | mm | 0.0796 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 62.69793 | mm | 0.251 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
