# Zoom lens, 13 elements, 1 to 32.965 mm, f/3.42 to 7.2

- lens: US10754130B2/example-4
- source: US10754130B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 32.965
- f_number: 3.42 to 7.2
- half_field_deg: 44.96 to 1.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 13 elements and 6 aspheric surfaces. The focal length is 1 to
32.965 mm at f/3.42 to 7.2, with a half field of 44.96 to 1.62 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.42015 | 44.9551 | 0.16548 | 6.38832 | 0.39352 | 2.38321 |
| 2 | 5.9808 | 5.34657 | 8.72693 | 5.36157 | 1.7221 | 3.44973 | 1.61509 |
| 3 | 32.96535 | 7.203 | 1.62031 | 9.39664 | 0.40187 | 3.18905 | 3.62632 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.70322 | 0.22458 | 1.85026 / 32.35 | element 1 |
| 2 | 8.14611 | 0.82738 | 1.497 / 81.73 | element 2 |
| 3 | -84.03805 | 0.02364 | air |  |
| 4 | 8.38065 | 0.62645 | 1.603 / 65.44 | element 3 |
| 5 | 68.95895 | d5 | air |  |
| 6 | 63.57118 | 0.1182 | 1.79063 / 44.98 | element 4, asphere |
| 7 | 1.54056 | 0.9314 | air | asphere |
| 8 | -3.04603 | 0.1182 | 1.83481 / 42.73 | element 5 |
| 9 | -39.872 | 0.02364 | air |  |
| 10 | 4.48765 | 0.50825 | 1.92286 / 20.88 | element 6 |
| 11 | -5.31701 | 0.09929 | air |  |
| 12 | -3.16089 | 0.1182 | 1.7859 / 44.17 | element 7 |
| 13 | 115.44226 | d13 | air |  |
| 14 | infinity | 0.16548 | air | stop |
| 15 | 1.58783 | 0.57917 | 1.618806 / 63.85 | element 8, asphere |
| 16 | -6.9553 | 0.02364 | air | asphere |
| 17 | 2.70168 | 0.41369 | 1.497 / 81.73 | element 9 |
| 18 | -6.50256 | 0.09456 | 1.881003 / 40.14 | element 10 |
| 19 | 1.35782 | 0.09456 | air |  |
| 20 | 2.16368 | 0.46097 | 1.497 / 81.73 | element 11 |
| 21 | -4.45314 | d21 | air |  |
| 22 | 5.04296 | 0.16548 | 1.497 / 81.73 | element 12 |
| 23 | 1.77689 | d23 | air | asphere |
| 24 | 2.56283 | 0.49643 | 1.5311 / 55.9 | element 13, asphere |
| 25 | 47.27909 | 0.14184 | air |  |
| 26 | infinity | 0.16784 | 1.5168 / 63.88 |  |
| 27 | infinity | 0.20093 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.81267E-03 | -2.34332E-04 | -7.72363E-05 | 6.22987E-06 |
| 7 | 0 | -2.80003E-03 | 0 | 0 | 0 |
| 15 | -0.3362 | -6.93015E-03 | 0 | 0 | 0 |
| 16 | 0 | 1.51906E-02 | -1.52515E-03 | 4.59659E-04 | 0 |
| 23 | 0 | -2.35558E-04 | 6.55486E-04 | -9.303E-03 | 0 |
| 24 | 2.2923 | -8.46026E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.20093 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 5.9808 | mm | 0.0239 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.20094 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 32.96535 | mm | 0.132 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.20093 | mm | 0.0165 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
