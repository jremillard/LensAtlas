# Zoom lens, 13 elements, 4.001 to 58.297 mm, f/1.42 to 3.63

- lens: US10558025B2/example-1
- source: US10558025B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.001 to 58.297
- f_number: 1.42 to 3.63
- half_field_deg: 43.15 to 3.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 13 elements and 8 aspheric surfaces. The focal length is
4.001 to 58.297 mm at f/1.42 to 3.63, with a half field of 43.15 to 3.4 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.001 | 1.417 | 43.15 | 0.401 | 33.728 | 10.618 | 0.999 | 7.557 | 2.19 |
| 2 | 14.36 | 2.395 | 13.8 | 21.095 | 13.034 | 7.177 | 5.013 | 7.64 | 1.534 |
| 3 | 58.297 | 3.63 | 3.4 | 32.932 | 1.197 | 1.195 | 11.52 | 7.635 | 1.014 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.358 | 1.4 | 1.85478 / 24.8 | element 1 |
| 2 | 34.099 | 9.961 | 1.497 / 81.54 | element 2 |
| 3 | 750.873 | 0.15 | air |  |
| 4 | 35.998 | 6.007 | 1.83481 / 42.73 | element 3 |
| 5 | 128.422 | d5 | air |  |
| 6 | 115.893 | 0.8 | 1.7725 / 49.6 | element 4 |
| 7 | 9.6 | 6.946 | air |  |
| 8 | -19.203 | 0.82 | 1.85135 / 40.1 | element 5, asphere |
| 9 | 18.055 | 0.828 | air | asphere |
| 10 | 28.409 | 3.119 | 2.00069 / 25.46 | element 6 |
| 11 | -42.211 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 21.462 | 4.5 | 1.8061 / 40.88 | element 7, asphere |
| 14 | -69.689 | 0.1 | air | asphere |
| 15 | 16.891 | 2.11 | 2.00069 / 25.46 | element 8 |
| 16 | 9.055 | 4.952 | 1.497 / 81.54 | element 9 |
| 17 | -35.239 | d17 | air |  |
| 18 | -29.799 | 0.858 | 1.51633 / 64.14 | element 10, asphere |
| 19 | 11.466 | d19 | air | asphere |
| 20 | 19.994 | 4.974 | 1.59201 / 67.02 | element 11, asphere |
| 21 | -11.555 | d21 | air | asphere |
| 22 | -67.886 | 0.523 | 1.92286 / 20.88 | element 12 |
| 23 | 9.332 | 3.735 | 1.90043 / 37.37 | element 13 |
| 24 | -50.184 | 4.825 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 1.419E-04 | -5.039E-06 | 1.1656E-07 | -1.4459E-09 | 6.937E-12 |
| 9 | 0 | 3.1502E-05 | -4.6522E-06 | 1.1052E-07 | -1.3514E-09 | 6.5108E-12 |
| 13 | 0 | -1.1778E-05 | -1.4823E-07 | 3.9038E-09 | -1.2515E-10 | 5.4754E-13 |
| 14 | 0 | 1.6142E-05 | -9.8514E-08 | -4.7755E-09 | 2.6274E-11 | -2.5866E-13 |
| 18 | 0 | -4.4383E-04 | 4.0371E-06 | 1.3468E-07 | -4.6965E-09 | 6.9962E-11 |
| 19 | 0 | -5.4052E-04 | -1.3916E-06 | 3.0352E-07 | -8.0286E-09 | 1.0508E-10 |
| 20 | 0 | -3.4323E-05 | -3.0201E-06 | 2.2878E-08 | -9.9332E-10 | 0 |
| 21 | 0 | 2.7302E-04 | -3.3353E-06 | 7.7118E-09 | -3.8748E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.001 | mm | 0.016 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.825 | mm | 0.0193 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 43.15 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 14.36 | mm | 0.0574 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.825 | mm | 0.0193 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 58.297 | mm | 0.233 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.825 | mm | 0.0291 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
