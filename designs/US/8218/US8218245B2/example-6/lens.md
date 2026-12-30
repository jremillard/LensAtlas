# Zoom lens, 14 elements, 14.28 to 69.6 mm, f/3.57 to 5.71

- lens: US8218245B2/example-6
- source: US8218245B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 14.28 to 69.6
- f_number: 3.57 to 5.71
- half_field_deg: 39.15 to 8.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens". It has 14 elements and 4 aspheric
surfaces. The focal length is 14.28 to 69.6 mm at f/3.57 to 5.71, with a half field of 39.15 to 8.93
degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 14.28 | 3.57 | 39.145 | 0.41 | 13.69 | 5.99 | 0.1 |
| 2 | 20.63 | 4.1 | 28.155 | 6.74 | 9.14 | 4.23 | 6.51 |
| 3 | 31.1 | 4.85 | 19.355 | 13.97 | 6.03 | 2.15 | 14.95 |
| 4 | 46.51 | 5.23 | 13.175 | 26.22 | 4.61 | 0.97 | 18.95 |
| 5 | 69.6 | 5.71 | 8.93 | 34.23 | 2.31 | 0.35 | 25.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.147 | 1.55 | 1.84666 / 23.78 | element 1 |
| 2 | 56.997 | 5.6 | 1.497 / 81.54 | element 2 |
| 3 | -349.532 | 0.15 | air |  |
| 4 | 37.139 | 3.3 | 1.58913 / 61.14 | element 3 |
| 5 | 67.345 | d5 | air |  |
| 6 | 82.089 | 0.08 | 1.5194 / 51.94 | element 4, asphere |
| 7 | 48.072 | 1.4 | 1.883 / 40.76 | element 5 |
| 8 | 10.155 | 5.64 | air |  |
| 9 | -27.77 | 1.2 | 1.618 / 63.33 | element 6 |
| 10 | 15.804 | 0.1 | air |  |
| 11 | 15.247 | 4.4 | 1.7552 / 27.51 | element 7 |
| 12 | -54.632 | 3.13 | air |  |
| 13 | -18.46 | 1.4 | 1.6968 / 55.53 | element 8 |
| 14 | -29.236 | d14 | air |  |
| 15 | infinity | 0.9 | air | stop |
| 16 | 26.843 | 2.75 | 1.4965 / 81.53 | element 9 |
| 17 | -166.37 | 0.15 | air |  |
| 18 | 16.735 | 4.32 | 1.51742 / 52.43 | element 10 |
| 19 | -31.564 | 1 | 1.816 / 46.62 | element 11 |
| 20 | 19.818 | d20 | air |  |
| 21 | 12.969 | 4.1 | 1.4965 / 81.53 | element 12, asphere |
| 22 | -83.449 | 0.3 | air | asphere |
| 23 | 61.229 | 1.1 | 1.883 / 40.76 | element 13 |
| 24 | 15.215 | 4.96 | 1.4965 / 81.53 | element 14 |
| 25 | -44.953 | d25 | air | asphere |
| 26 | infinity | 4.57 | 1.51633 / 64.14 |  |
| 27 | infinity | 31.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -98.366 | 6.37486E-05 | -3.48624E-07 | 1.54178E-09 | -3.77516E-12 |
| 21 | 0.194 | -3.04099E-05 | -3.2043E-07 | 3.56484E-09 | -5.12651E-11 |
| 22 | -228.649 | -5.28238E-05 | 1.43724E-07 | -2.84891E-09 | 6.56621E-12 |
| 25 | -70.088 | 7.71053E-06 | 2.20903E-06 | -1.38756E-08 | 1.63404E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28 | mm | 0.0571 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 34.13 | mm | 0.137 | printed | lens table of Example 6 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.145 deg, position 1 | 11.15 | mm | 0.223 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 20.63 | mm | 0.0825 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 40.54 | mm | 0.162 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 31.1 | mm | 0.124 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 48.99 | mm | 0.196 | printed | lens table of Example 6 in text.md |
| f_4 | focal length | position 4 | 46.51 | mm | 0.186 | printed | lens table of Example 6 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 52.99 | mm | 0.212 | printed | lens table of Example 6 in text.md |
| f_5 | focal length | position 5 | 69.6 | mm | 0.278 | printed | lens table of Example 6 in text.md |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 59.64 | mm | 0.239 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
