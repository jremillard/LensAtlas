# Zoom lens, 11 elements, 6.46 to 31 mm, f/3.58 to 4.19

- lens: US7154680B2/example-4
- source: US7154680B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.46 to 31
- f_number: 3.58 to 4.19
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging system using
the same". It has 11 elements and 4 aspheric surfaces. The focal length is 6.46 to 31 mm at f/3.58
to 4.19. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.46 | 3.58 | not given | 1 | 6.4 | 10.66 | 9.61 | 1.8 |
| 2 | 14.072 | 4.39 | not given | 8.92 | 3.7 | 3.82 | 5.67 | 7.37 |
| 3 | 31 | 4.19 | not given | 17.05 | 1 | 1 | 6.3 | 4.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.395 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 17.823 | 1.8 | air | asphere |
| 3 | infinity | 9.87 | 1.834 / 37.16 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 35.551 | 2.74 | 1.72916 / 54.68 | element 2 |
| 6 | -17.149 | d6 | air |  |
| 7 | -21.18 | 0.8 | 1.8061 / 40.92 | element 3 |
| 8 | 5.516 | 0.72 | air | asphere |
| 9 | 8.846 | 1.05 | 1.497 / 81.54 | element 4 |
| 10 | 6.611 | 1.56 | 1.84666 / 23.78 | element 5 |
| 11 | 10.991 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 12.024 | 1.31 | 1.84666 / 23.78 | element 6 |
| 14 | 23.772 | d14 | air |  |
| 15 | 9.006 | 2.03 | 1.58313 / 59.46 | element 7, asphere |
| 16 | -48.129 | 0.49 | air | asphere |
| 17 | 19.488 | 1.98 | 1.497 / 81.54 | element 8 |
| 18 | -12.052 | 1 | 1.80518 / 25.42 | element 9 |
| 19 | 35.997 | d19 | air |  |
| 20 | 12.563 | 2.35 | 1.497 / 81.54 | element 10 |
| 21 | -10.563 | 0.55 | air |  |
| 22 | -6.788 | 0.89 | 1.804 / 46.57 | element 11 |
| 23 | -19.068 | d23 | air |  |
| 24 | infinity | 0.76 | 1.54771 / 62.84 |  |
| 25 | infinity | 0.55 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 3.015 | 3.50177E-05 | 7.94243E-09 | 2.91877E-09 | -1.20085E-10 |
| 8 | -0.606 | -1.87418E-04 | 4.40367E-07 | -8.67768E-07 | 8.72107E-08 |
| 15 | -0.244 | -9.38372E-06 | 3.69153E-08 | -2.88283E-07 | 0 |
| 16 | 0 | 1.36917E-04 | -9.90255E-07 | -4.95194E-07 | 7.90654E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.46 | mm | 0.0258 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 14.072 | mm | 0.0563 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 31 | mm | 0.124 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
