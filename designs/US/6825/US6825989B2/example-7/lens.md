# Zoom lens, 17 elements, 7.26 to 74.75 mm, f/2.8 to 3.5

- lens: US6825989B2/example-7
- source: US6825989B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 7.26 to 74.75
- f_number: 2.8 to 3.5
- half_field_deg: 38.48 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 17 elements and 3 aspheric
surfaces. The focal length is 7.26 to 74.75 mm at f/2.8 to 3.5, with a half field of 38.48 to 4.1
degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d17 | d22 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.25994 | 2.8 | 38.48 | 1.57613 | 35.33624 | 27.90225 | 2.01227 | 4.3506 |
| 2 | 12.99979 | 3.2736 | not given | 10.58693 | 14.67575 | 18.46229 | 6.50604 | 6.30937 |
| 3 | 23.2996 | 3.5 | 13.03 | 29.66082 | 7.05728 | 13.50552 | 11.6408 | 6.83154 |
| 4 | 41.72935 | 3.5 | not given | 47.22031 | 3.95447 | 9.05177 | 16.22329 | 6.23847 |
| 5 | 74.74958 | 3.5 | 4.1 | 57.38048 | 2.57253 | 1.02205 | 23.37367 | 5.6366 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.2906 | 2.6 | 1.84666 / 23.78 | element 1 |
| 2 | 79.719 | 0.4683 | air |  |
| 3 | 88.0849 | 6.7955 | 1.497 / 81.54 | element 2 |
| 4 | -928.245 | 0.2 | air |  |
| 5 | 61.1424 | 5.7149 | 1.60311 / 60.64 | element 3 |
| 6 | 290.998 | d6 | air |  |
| 7 | 858.6153 | 1.7 | 1.7725 / 49.6 | element 4 |
| 8 | 17.2556 | 8.7043 | air |  |
| 9 | -65.5194 | 0.2 | 1.53508 / 40.94 | element 5, asphere |
| 10 | -103.0065 | 1.3 | 1.7725 / 49.6 | element 6 |
| 11 | 207.4789 | 3.9972 | air |  |
| 12 | -29.5057 | 1.2706 | 1.60311 / 60.64 | element 7 |
| 13 | -34720 | 4.4191 | 1.84666 / 23.78 | element 8 |
| 14 | -39.4285 | d14 | air |  |
| 15 | -14.2222 | 1.3 | 1.7725 / 49.6 | element 9 |
| 16 | -15.6911 | 0.9994 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 29.1466 | 5.3713 | 1.497 / 81.54 | element 10, asphere |
| 19 | -55.21 | 0.1 | air |  |
| 20 | -2878.6841 | 1.0357 | 1.69895 / 30.13 | element 11 |
| 21 | 26.7931 | 5.3045 | 1.618 / 63.33 | element 12 |
| 22 | -52.961 | d22 | air |  |
| 23 | -72.6679 | 0.9 | 1.51633 / 64.14 | element 13 |
| 24 | 14.0385 | 3.1899 | 1.84666 / 23.78 | element 14 |
| 25 | 23.1764 | 7.59111 | air |  |
| 26 | 34.1187 | 4.0924 | 1.497 / 81.54 | element 15, asphere |
| 27 | -27.1159 | 0.15 | air |  |
| 28 | -179.2221 | 4.5403 | 1.618 / 63.33 | element 16 |
| 29 | -13.8901 | 1 | 1.84666 / 23.78 | element 17 |
| 30 | -48.2993 | d30 | air |  |
| 31 | infinity | 16 | 1.51633 / 64.14 |  |
| 32 | infinity | 1 | air |  |
| 33 | infinity | 2.6 | 1.54771 / 62.84 |  |
| 34 | infinity | 1 | air |  |
| 35 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 36 | infinity | 1.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | 2.2685E-05 | -9.9328E-09 | 6.5515E-11 |
| 18 | 0 | -1.5955E-05 | 1.031533E-08 | -9.0638E-11 |
| 26 | 0 | -1.7668E-05 | -1.6378E-09 | 5.8919E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.25994 | mm | 0.029 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 12.99979 | mm | 0.052 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 23.2996 | mm | 0.0932 | printed | lens table of Example 7 in text.md |
| f_4 | focal length | position 4 | 41.72935 | mm | 0.167 | printed | lens table of Example 7 in text.md |
| f_5 | focal length | position 5 | 74.74958 | mm | 0.299 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
