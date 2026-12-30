# Zoom lens, 8 elements, 6.62 to 19.1 mm, f/2.04 to 2.93

- lens: US6674473B1/example-2
- source: US6674473B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.62 to 19.1
- f_number: 2.04 to 2.93
- half_field_deg: 31.95 to 11.89
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Image pickup apparatus". It has 8 elements
and 2 aspheric surfaces. The focal length is 6.62 to 19.1 mm at f/2.04 to 2.93, with a half field of
31.95 to 11.89 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d8 | d13 | d15 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.62 | 2.04 | 31.95 | 1 | 17.4769 | 8.2911 | 3.6636 | 2.6597 | 0.947742 |
| 2 | 11.26 | 2.3 | 19.345 | 11.1208 | 7.3561 | 6.0038 | 4.3896 | 4.221 | 0.947748 |
| 3 | 19.1 | 2.93 | 11.895 | 16.9659 | 1.511 | 1.497 | 5.9973 | 7.1201 | 0.947791 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.3034 | 5.2797 | 1.48915 / 70.23 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 20.8569 | 1.25 | 1.85504 / 23.78 | element 2 |
| 4 | 8.8296 | 6.8718 | air |  |
| 5 | -27.1565 | 1 | 1.48915 / 70.23 | element 3 |
| 6 | 11.5347 | 3.9456 | 1.85504 / 23.78 | element 4 |
| 7 | 37.719 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 20.0455 | 2.6165 | 1.57098 / 71.3 | element 5, asphere |
| 10 | -29.3358 | 0.2 | air |  |
| 11 | 9.0271 | 5.5316 | 1.77621 / 49.6 | element 6 |
| 12 | 82.0666 | 0.9 | 1.85504 / 23.78 | element 7 |
| 13 | 5.826 | d13 | air |  |
| 14 | 11.0356 | 2.0471 | 1.59142 / 61.28 | element 8, asphere |
| 15 | -35.4897 | d15 | air |  |
| 16 | infinity | 0.8 | 1.51825 / 64.14 |  |
| 17 | infinity | 1.8 | 1.54979 / 62.84 |  |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.75 | 1.51825 / 64.14 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | -6.09597E-05 | 1.98645E-07 | 3.03497E-08 | -3.82462E-09 | 1.06173E-10 |
| 14 | 0 | -5.31919E-05 | -1.01532E-05 | 1.35032E-06 | -7.60925E-08 | 1.54969E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.95 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11.26 | mm | 0.045 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.95 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 19.1 | mm | 0.0764 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.95 | mm | 0.00955 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
