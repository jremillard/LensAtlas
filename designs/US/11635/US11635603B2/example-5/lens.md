# Zoom lens, 18 elements, 18.5 to 137.2 mm, f/3.23 to 5.94

- lens: US11635603B2/example-5
- source: US11635603B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 137.2
- f_number: 3.23 to 5.94
- half_field_deg: 39.05 to 5.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical apparatus
and manufacturing method for variable power optical system". It has 18 elements and 3 aspheric
surfaces. The focal length is 18.5 to 137.2 mm at f/3.23 to 5.94, with a half field of 39.05 to 5.72
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d15 | d21 | d24 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.23 | 39.05 | 1.5 | 3.056 | 27 | 2.5 | 13.683 | 38.017822 |
| 2 | 69.5 | 5.27 | 11.185 | 27.643 | 4.3 | 7.501 | 9.585 | 6.598 | 69.513577 |
| 3 | 137.2 | 5.94 | 5.72 | 46.848 | 7.199 | 3 | 11.183 | 5 | 78.410297 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 240 | 2 | 1.800999 / 34.96 | element 1 |
| 2 | 52.7117 | 8.1 | 1.49782 / 82.51 | element 2 |
| 3 | -443.0237 | 0.1 | air |  |
| 4 | 64.5223 | 6.447 | 1.696797 / 55.52 | element 3 |
| 5 | -936.2592 | d5 | air |  |
| 6 | 500 | 0.15 | 1.55389 / 38.23 | element 4, asphere |
| 7 | 822.4858 | 1.2 | 1.772499 / 49.61 | element 5 |
| 8 | 18.2758 | 5.256 | air |  |
| 9 | -165.4567 | 1 | 1.816 / 46.62 | element 6 |
| 10 | 19.8601 | 3.118 | 1.622049 / 36.15 | element 7 |
| 11 | 32.0132 | 1 | air |  |
| 12 | 29.4566 | 4.897 | 1.84666 / 23.78 | element 8 |
| 13 | -55.0484 | d13 | air |  |
| 14 | -49.4019 | 1 | 1.816 / 46.62 | element 9, asphere |
| 15 | 61.9839 | d15 | air |  |
| 16 | infinity | 0.4 | air | stop |
| 17 | 48.3794 | 3.113 | 1.639999 / 60.09 | element 10 |
| 18 | -39.1683 | 0.1 | air |  |
| 19 | 26.2287 | 4.086 | 1.48749 / 70.4 | element 11 |
| 20 | -26.5392 | 1 | 1.84666 / 23.78 | element 12 |
| 21 | -148.2799 | d21 | air |  |
| 22 | -42.1109 | 1 | 1.729157 / 52.66 | element 13, asphere |
| 23 | 16.2392 | 2.676 | 1.85026 / 31.35 | element 14 |
| 24 | 40.3742 | d24 | air |  |
| 25 | -302.1886 | 4.124 | 1.49782 / 82.51 | element 15 |
| 26 | -25.5978 | 0.1 | air |  |
| 27 | 141.8594 | 2.868 | 1.557443 / 45.43 | element 16 |
| 28 | -91.1593 | 0.1 | air |  |
| 29 | 62.4497 | 6.548 | 1.48749 / 70.4 | element 17 |
| 30 | -19.7577 | 1.301 | 1.834807 / 44.72 | element 18 |
| 31 | -154.3786 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.02178E-06 | -1.91245E-08 | 5.41632E-11 | -7.16953E-14 |
| 14 | 0 | 6.73106E-06 | 1.51641E-08 | -6.05979E-11 | 0 |
| 22 | 0 | 6.96942E-06 | 4.75469E-10 | 2.28841E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.02 | mm | 0.152 | printed | lens table of Example 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.05 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 69.5 | mm | 0.278 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 69.51 | mm | 0.278 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 137.2 | mm | 0.549 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 78.41 | mm | 0.314 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
