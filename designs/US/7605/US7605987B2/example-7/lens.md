# Zoom lens, 9 elements, 6.59 to 44.66 mm, f/3.38 to 4.91

- lens: US7605987B2/example-7
- source: US7605987B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.59 to 44.66
- f_number: 3.38 to 4.91
- half_field_deg: 33.42 to 5.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and imaging apparatus
incorporating the same". It has 9 elements and 5 aspheric surfaces. The focal length is 6.59 to
44.66 mm at f/3.38 to 4.91. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.59 | 3.38 | 33.42 | 0.51 | 15.31 | 4.33 | 4.79 |
| 2 | 17.07 | 4.25 | 12.93 | 6.1 | 7.69 | 8.7 | 5.9 |
| 3 | 44.66 | 4.91 | 5.01 | 10.94 | 0.96 | 13.38 | 2.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30 | 0.8 | 1.94595 / 17.98 | element 1 |
| 2 | 19.427 | 0.15 | air |  |
| 3 | 15.261 | 3.25 | 1.6935 / 53.2 | element 2 |
| 4 | -46.728 | d4 | air | asphere |
| 5 | -25.34 | 0.9 | 1.83481 / 42.71 | element 3, asphere |
| 6 | 22 | 1.42 | air |  |
| 7 | -15.101 | 0.65 | 1.883 / 40.76 | element 4 |
| 8 | 10.029 | 0.43 | air |  |
| 9 | 12.988 | 1.83 | 1.94595 / 17.98 | element 5 |
| 10 | -444.889 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 4.675 | 2.3 | 1.58313 / 59.46 | element 6, asphere |
| 13 | -22.162 | 0.15 | air | asphere |
| 14 | 5.902 | 1.25 | 1.48749 / 70.44 | element 7 |
| 15 | 7.682 | 0.5 | 2.00069 / 25.46 | element 8 |
| 16 | 3.311 | d16 | air |  |
| 17 | 17.539 | 2.7 | 1.52542 / 55.78 | element 9, asphere |
| 18 | -18.997 | d18 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 3.91299E-05 | -2.37241E-08 | -9.74933E-10 | 9.42297E-12 | -1.13462E-09 |
| 5 | 0 | 2.8902E-04 | -3.84414E-06 | 1.02143E-07 | -1.03098E-09 | -1.13462E-09 |
| 12 | 0 | -7.85176E-04 | -1.27107E-05 | -2.05E-06 | 3.09824E-07 | -1.13462E-09 |
| 13 | 0 | 7.37881E-04 | 7.72037E-06 | -2.42546E-06 | 5.98491E-07 | -1.13462E-09 |
| 17 | 0 | 1.47559E-04 | 2.22902E-05 | -1.71059E-06 | 6.96801E-08 | -1.13462E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.59 | mm | 0.0264 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 17.07 | mm | 0.0683 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 44.66 | mm | 0.179 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
