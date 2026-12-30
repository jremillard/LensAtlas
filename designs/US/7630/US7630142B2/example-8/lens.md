# Zoom lens, 13 elements, 6.32 to 60.99 mm, f/3.56 to 5.5

- lens: US7630142B2/example-8
- source: US7630142B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.32 to 60.99
- f_number: 3.56 to 5.5
- half_field_deg: 33.605 to 3.665
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Bent type zoom optical system and imaging
system using the same". It has 13 elements and 7 aspheric surfaces. The focal length is 6.32 to
60.99 mm at f/3.56 to 5.5. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.32 | 3.56 | 33.605 | 0.59 | 15.45 | 9.32 | 1.39 | 3.84 | 9.25 |
| 2 | 18.3 | 3.99 | 11.685 | 10.85 | 5.17 | 1.43 | 4.54 | 5.62 | 12.22 |
| 3 | 60.99 | 5.5 | 3.665 | 19.15 | 1.1 | 1 | 8.82 | 12.13 | 1.85 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 673.793 | 1.3 | 1.84666 / 23.78 | element 1 |
| 2 | 52.632 | 2.77 | 1.48749 / 70.23 | element 2 |
| 3 | -106.741 | 0.15 | air |  |
| 4 | 20.563 | 3.26 | 1.58913 / 61.28 | element 3, asphere |
| 5 | -393.064 | d5 | air | asphere |
| 6 | -165.505 | 0.9 | 1.7432 / 49.34 | element 4 |
| 7 | 7.887 | 2.98 | air | asphere |
| 8 | -19.686 | 0.83 | 1.7725 / 49.6 | element 5 |
| 9 | 19.904 | 1.71 | 1.92286 / 20.88 | element 6 |
| 10 | 212.774 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 142.798 | 1.33 | 1.60311 / 60.64 | element 7 |
| 13 | -30.008 | 11 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | 13.668 | 4.51 | 1.497 / 81.61 | element 8, asphere |
| 16 | -14.634 | 0.15 | air | asphere |
| 17 | -68.494 | 0.85 | 1.83481 / 42.71 | element 9 |
| 18 | 33.935 | 1.7 | 1.6727 / 32.1 | element 10 |
| 19 | -201.057 | d19 | air |  |
| 20 | 27.102 | 3.57 | 1.497 / 81.61 | element 11 |
| 21 | -13.854 | 0.78 | 1.90366 / 31.31 | element 12 |
| 22 | 25.01 | d22 | air |  |
| 23 | 154.36 | 2.67 | 1.58913 / 61.28 | element 13, asphere |
| 24 | -13.456 | d24 | air | asphere |
| 25 | infinity | 0.85 | 1.54771 / 62.84 |  |
| 26 | infinity | 0.5 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.054 | 1.31074E-06 | -7.65863E-08 | -2.61029E-10 | 1.36136E-12 |
| 5 | -0.054 | 1.31905E-05 | -1.45275E-07 | 4.13701E-10 | -9.4873E-14 |
| 7 | -0.054 | -1.79208E-04 | 4.8533E-06 | -2.03327E-07 | 2.13211E-09 |
| 15 | -0.054 | -1.06426E-04 | 1.35813E-06 | -2.53397E-08 | -2.47379E-10 |
| 16 | 0 | 4.1882E-05 | 1.96264E-06 | -4.33068E-08 | 3.29718E-09 |
| 23 | 0 | -1.83225E-04 | 7.52358E-06 | -1.22202E-07 | 3.29718E-09 |
| 24 | 0 | -5.69683E-05 | 5.02624E-06 | -8.57219E-08 | 3.13423E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.32 | mm | 0.0253 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 18.3 | mm | 0.0732 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 60.99 | mm | 0.244 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
