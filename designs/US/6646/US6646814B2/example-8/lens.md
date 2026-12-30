# Zoom lens, 14 elements, 9.16 to 35.3 mm, f/2 to 2.45

- lens: US6646814B2/example-8
- source: US6646814B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.16 to 35.3
- f_number: 2 to 2.45
- half_field_deg: 34.1 to 9.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens, and image pickup device using
the same". It has 14 elements and 2 aspheric surfaces. The focal length is 9.16 to 35.3 mm at f/2 to
2.45, with a half field of 34.1 to 9.5 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d19 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.16 | 2 | 34.1 | 1.13 | 29.49 | 11.25 | 7.1 | 6.27 | 1.245445 |
| 2 | 18.42 | 2.13 | 17.8 | 18.16 | 12.46 | 7.93 | 7.57 | 9.13 | 1.243378 |
| 3 | 35.3 | 2.45 | 9.5 | 28.36 | 2.26 | 1.46 | 10.25 | 12.91 | 1.240066 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.273 | 2.5 | 1.84666 / 23.78 | element 1 |
| 2 | 51 | 7.51 | 1.618 / 63.33 | element 2 |
| 3 | 311.967 | 0.2 | air |  |
| 4 | 48.348 | 5.24 | 1.6968 / 55.53 | element 3 |
| 5 | 127.44 | d5 | air |  |
| 6 | 92.984 | 1.86 | 1.757 / 47.82 | element 4 |
| 7 | 12.801 | 6.2 | air |  |
| 8 | infinity | 1.44 | 1.84666 / 23.78 | element 5 |
| 9 | 40.785 | 2.6 | air |  |
| 10 | -87.048 | 1.3 | 1.48749 / 70.21 | element 6 |
| 11 | 18.302 | 4.34 | 1.80518 / 25.42 | element 7 |
| 12 | infinity | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 41.36 | 2.55 | 1.84666 / 23.78 | element 8 |
| 15 | 110.2 | 2.21 | air |  |
| 16 | 20.73 | 3.2 | 1.6935 / 53.2 | element 9, asphere |
| 17 | -200.434 | 0.15 | air |  |
| 18 | 30.929 | 1.12 | 1.80518 / 25.42 | element 10 |
| 19 | 15.082 | d19 | air |  |
| 20 | -11.234 | 1.1 | 1.80518 / 25.42 | element 11 |
| 21 | -30.929 | 3.29 | 1.618 / 63.33 | element 12 |
| 22 | -13.067 | 0.15 | air |  |
| 23 | 59.024 | 3.33 | 1.497 / 81.54 | element 13 |
| 24 | -36.069 | 0.15 | air |  |
| 25 | 95.008 | 2.53 | 1.6935 / 53.2 | element 14 |
| 26 | -74.694 | d26 | air | asphere |
| 27 | infinity | 17 | 1.51633 / 64.14 |  |
| 28 | infinity | 1 | air |  |
| 29 | infinity | 1.6 | 1.54771 / 62.84 |  |
| 30 | infinity | 1 | air |  |
| 31 | infinity | 0.75 | 1.523 / 55 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -1.2245E-05 | -1.9046E-08 | 2.2769E-10 | -1.3373E-12 |
| 26 | 0 | 6.8898E-06 | 6.0919E-09 | -1.1582E-10 | 4.1014E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.16 | mm | 0.0366 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 18.42 | mm | 0.0737 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 35.3 | mm | 0.141 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
