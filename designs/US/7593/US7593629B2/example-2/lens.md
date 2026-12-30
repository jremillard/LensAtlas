# Zoom lens, 11 elements, 6.46 to 31.001 mm, f/3.64 to 4.43

- lens: US7593629B2/example-2
- source: US7593629B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.46 to 31.001
- f_number: 3.64 to 4.43
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging system using
the same". It has 11 elements and 4 aspheric surfaces. The focal length is 6.46 to 31.001 mm at
f/3.64 to 4.43. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d20 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.46 | 3.64 | not given | 1 | 18.86 | 8.44 | 6.8 | 10.49 | 1.91 |
| 2 | 13.87 | 3.99 | not given | 10.93 | 8.94 | 4.11 | 11.13 | 9.6 | 2.8 |
| 3 | 31.001 | 4.43 | not given | 18.86 | 1 | 2.07 | 13.07 | 11.4 | 1.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9484.771 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 21.472 | 1.8 | air | asphere |
| 3 | infinity | 10.4 | 1.834 / 37.16 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 41.426 | 3.18 | 1.7432 / 49.34 | element 2 |
| 6 | -18.992 | d6 | air |  |
| 7 | -18.723 | 1 | 1.8061 / 40.71 | element 3 |
| 8 | 9.372 | 1.91 | air | asphere |
| 9 | -20.685 | 1.07 | 1.8061 / 40.92 | element 4 |
| 10 | 635.707 | 0.1 | air |  |
| 11 | 39.589 | 2.06 | 1.84666 / 23.78 | element 5 |
| 12 | -21.78 | d12 | air |  |
| 13 | infinity | 1.01 | air | stop |
| 14 | 28.468 | 2.52 | 1.8061 / 40.92 | element 6 |
| 15 | 118.663 | d15 | air |  |
| 16 | 28.871 | 5 | 1.48749 / 70.23 | element 7, asphere |
| 17 | -11.414 | 0.1 | air | asphere |
| 18 | 1849.026 | 1.48 | 1.72916 / 54.68 | element 8 |
| 19 | -33.641 | 1.1 | 1.80518 / 25.43 | element 9 |
| 20 | 35.506 | d20 | air |  |
| 21 | infinity | d21 | air |  |
| 22 | 14.028 | 0.8 | 1.84666 / 23.78 | element 10 |
| 23 | 6.567 | 0.16 | air |  |
| 24 | 6.982 | 2.9 | 1.72916 / 54.68 | element 11 |
| 25 | 93.363 | d25 | air |  |
| 26 | infinity | 0.76 | 1.54771 / 62.84 |  |
| 27 | infinity | 0.55 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.748 | 5.4285E-05 | 1.60485E-07 | 5.72772E-10 | 1.54234E-11 |
| 8 | -0.769 | -1.73713E-04 | 1.43381E-06 | -6.28482E-08 | 1.23906E-09 |
| 16 | -10.741 | -2.36898E-04 | -2.98324E-06 | -1.16695E-07 | 0 |
| 17 | 0 | -8.67559E-05 | -1.50524E-06 | -9.02808E-08 | 8.16542E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.46 | mm | 0.0258 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 13.87 | mm | 0.0555 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 31.001 | mm | 0.124 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
