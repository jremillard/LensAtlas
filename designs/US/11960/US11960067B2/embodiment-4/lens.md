# Zoom lens, 6 elements, 13.04 to 26.08 mm, f/2.9 to 4.43

- lens: US11960067B2/embodiment-4
- source: US11960067B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.04 to 26.08
- f_number: 2.9 to 4.43
- half_field_deg: 12.2 to 6.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Zoom lens group". It has 6 elements
and 4 aspheric surfaces. The focal length is 13.04 to 26.08 mm at f/2.9 to 4.43, with a half field
of 12.2 to 6.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 13.04 | 2.9 | 12.2 | 10.4543 | 8.67 | 3.62 |
| 2 | 14.67 | 3.54 | 10.9 | 8.1743 | 9.69 | 3.55 |
| 3 | 26.08 | 4.43 | 6.15 | 0.3043 | 16.7 | 2.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.7574 | 4.8626 | 1.81 / 35 | element 1 |
| 2 | 13.8706 | 1.633 | 1.93 / 20.9 | element 2 |
| 3 | 334.2591 | d3 | air |  |
| 4 | infinity | 0.2557 | air | stop |
| 5 | 8.4193 | 3.1774 | 1.55 / 56.1 | element 3, asphere |
| 6 | -38.5249 | 0.05 | air | asphere |
| 7 | 8.7678 | 1.9386 | 1.77 / 49.1 | element 4 |
| 8 | -13.9766 | 2.3 | 1.73 / 27.8 | element 5 |
| 9 | 4.6835 | d9 | air |  |
| 10 | -6.9426 | 1.3799 | 1.68 / 19.2 | element 6, asphere |
| 11 | -5.1598 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 7.0139e-05 | 1.9447e-05 | -2.9696e-06 | 4.72e-07 | -3.7949e-08 | 1.6375e-09 | -2.8454e-11 |
| 6 | 0 | 0.00047255 | 2.9338e-05 | -4.9024e-06 | 8.6133e-07 | -7.6288e-08 | 3.6374e-09 | -6.9011e-11 |
| 10 | 0 | -0.00060232 | -5.1024e-05 | 1.4877e-05 | -2.4845e-06 | 1.1474e-07 |  |  |
| 11 | 0 | 0.00034023 | -3.181e-05 | 9.1801e-06 | -1.2078e-06 | 4.741e-08 |  |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.04 | mm | 0.0522 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 14.67 | mm | 0.0587 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 26.08 | mm | 0.104 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent gives the stop only in words, 0.2557 in front of its surface 4. It is surface 4 here,
  so the later surfaces have a number that is higher by one than in the patent.
- The printed total lengths of the three states show that D3 is the whole space between the first
  two groups; the stop stands in it, 0.2557 in front of the second group.
- Focal lengths: `f_1` (calculated 12.92) and `f_2` (calculated 14.55) are 0.9 and 0.8 % below the
  printed values, because the indices are printed with two decimals only.
