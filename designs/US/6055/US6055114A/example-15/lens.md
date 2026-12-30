# Zoom lens, 15 elements, 28.8 to 194.001 mm, f/2.9

- lens: US6055114A/example-15
- source: US6055114A
- example: Example 15, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.8 to 194.001
- f_number: 2.9
- half_field_deg: 38.13 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens optical system". It has 15 elements and
2 aspheric surfaces. The focal length is 28.8 to 194.001 mm at f/2.9, with a half field of 38.13 to
6.17 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d20 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8002 | 2.9 | 38.135 | 1.5 | 8.2306 | 43.4664 | 21.1458 | 50.893068 |
| 2 | 70.0004 | 2.9 | 16.65 | 27.0603 | 10.6283 | 18.2124 | 8.5565 | 77.27093 |
| 3 | 140.001 | 2.9 | 8.515 | 48.2785 | 11.2283 | 7.4043 | 3.685 | 90.074456 |
| 4 | 194.001 | 2.9 | 6.17 | 56.6649 | 11.8283 | 1.75 | 1.7 | 91.98118 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.1024 | 1.5 | 1.92286 / 20.88 | element 1 |
| 2 | 80.6231 | 1 | air |  |
| 3 | 80.2776 | 10.58 | 1.603 / 65.42 | element 2 |
| 4 | -717.9301 | 0.1 | air |  |
| 5 | 76.6585 | 4.4 | 1.6516 / 58.44 | element 3 |
| 6 | 131.184 | d6 | air |  |
| 7 | 188.4345 | 1.2 | 1.8042 / 46.51 | element 4, asphere |
| 8 | 30.4799 | 7.92 | air |  |
| 9 | -249.2295 | 0.9 | 1.7725 / 49.61 | element 5 |
| 10 | 53.8578 | 3.94 | 1.84666 / 23.83 | element 6 |
| 11 | infinity | d11 | air |  |
| 12 | -44.0313 | 1 | 1.6228 / 56.93 | element 7 |
| 13 | 51.805 | 3.28 | 1.84666 / 23.83 | element 8 |
| 14 | 221.8299 | d14 | air |  |
| 15 | infinity | 0.7 | air | stop |
| 16 | 77.7674 | 3.45 | 1.59319 / 67.87 | element 9 |
| 17 | -1048.4714 | 0.1 | air |  |
| 18 | 53.49 | 8.33 | 1.49782 / 82.52 | element 10 |
| 19 | -51.9829 | 1 | 1.835 / 42.97 | element 11 |
| 20 | infinity | d20 | air |  |
| 21 | 303.6197 | 3 | 1.755 / 52.32 | element 12, asphere |
| 22 | -98.6602 | 3.6 | air |  |
| 23 | 133.343 | 13 | 1.603 / 65.47 | element 13 |
| 24 | -44.7587 | 0.1 | air |  |
| 25 | -117.7427 | 7 | 1.8061 / 33.27 | element 14 |
| 26 | 46.8016 | 6.47 | air |  |
| 27 | 349.8673 | 3.56 | 1.8042 / 46.51 | element 15 |
| 28 | -96.9906 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1.2776 | 5.0309E-07 | -9.02122E-10 | 1.8481E-12 | -1.2671E-15 |
| 21 | 0.4967 | -4.7622E-06 | -7.5477E-10 | -1.3935E-12 | -5.6857E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8002 | mm | 0.115 | printed | lens table of Example 15 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 50.8695 | mm | 0.203 | printed | lens table of Example 15 in text.md |
| f_2 | focal length | position 2 | 70.0004 | mm | 0.28 | printed | lens table of Example 15 in text.md |
| f_3 | focal length | position 3 | 140.001 | mm | 0.56 | printed | lens table of Example 15 in text.md |
| f_4 | focal length | position 4 | 194.001 | mm | 0.776 | printed | lens table of Example 15 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 77.2317 | mm | 0.309 | printed | lens table of Example 15 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 90.0235 | mm | 0.36 | printed | lens table of Example 15 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 91.927 | mm | 0.368 | printed | lens table of Example 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
