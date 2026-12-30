# Zoom lens, 11 elements, 6.39674 to 62.7004 mm, f/2.8042 to 3.5811

- lens: US6829101B2/example-9
- source: US6829101B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.39674 to 62.7004
- f_number: 2.8042 to 3.5811
- half_field_deg: 30.3 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and image pickup apparatus". It has
11 elements and 3 aspheric surfaces. The focal length is 6.39674 to 62.7004 mm at f/2.8042 to
3.5811, with a half field of 30.3 to 3.3 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.39674 | 2.8042 | 30.3 | 1 | 23.39609 | 5.09037 | 3.9765 | 4.89013 |
| 2 | 19.90008 | 3.4621 | 10.3 | 13.05245 | 11.34368 | 0.98019 | 5.27791 | 7.69891 |
| 3 | 62.7004 | 3.5811 | 3.3 | 22.1961 | 2.2 | 0.8 | 10.9159 | 2.24107 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.0685 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 30.5349 | 0.16 | air |  |
| 3 | 31.4093 | 6.15 | 1.497 / 81.54 | element 2 |
| 4 | -375.8331 | 0.15 | air |  |
| 5 | 25.702 | 4.25 | 1.618 / 63.33 | element 3 |
| 6 | 96.3347 | d6 | air |  |
| 7 | 107.1331 | 1.1 | 1.883 / 40.76 | element 4 |
| 8 | 8.5079 | 4.2 | air |  |
| 9 | -22.4321 | 0.85 | 1.51823 / 58.9 | element 5 |
| 10 | 10.735 | 3.55 | 1.84666 / 23.78 | element 6 |
| 11 | 60.3091 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.8716 | 3.5 | 1.618 / 63.33 | element 7, asphere |
| 14 | -9.9498 | 0.8 | 1.6968 / 55.53 | element 8 |
| 15 | -31.386 | 0.2 | air |  |
| 16 | 12.1116 | 2.2 | 1.48749 / 70.23 | element 9 |
| 17 | 30.8177 | 0.8 | 1.71736 / 29.52 | element 10 |
| 18 | 5.0799 | d18 | air |  |
| 19 | 10.0882 | 2.9 | 1.497 / 81.54 | element 11, asphere |
| 20 | -35.7059 | d20 | air | asphere |
| 21 | infinity | 1.2 | 1.51633 / 64.14 |  |
| 22 | infinity | 1.1 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.8 | air |  |
| 24 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.9794 | 3.516E-05 | 1.8145E-07 | -3.9751E-09 | 0 |
| 19 | 0.4551 | -1.881E-04 | -8.4565E-06 | 7.7469E-07 | -1.7709E-08 |
| 20 | 29.7489 | -8.9536E-05 | -1.01E-05 | 9.8405E-07 | -1.8918E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.39674 | mm | 0.0256 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 19.90008 | mm | 0.0796 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 62.7004 | mm | 0.251 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
