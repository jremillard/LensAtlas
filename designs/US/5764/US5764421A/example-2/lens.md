# Zoom lens, 8 elements, 28.8 to 48.5 mm, f/4.12 to 5.77

- lens: US5764421A/example-2
- source: US5764421A
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 48.5
- f_number: 4.12 to 5.77
- half_field_deg: 36.9 to 24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system having minimal aberration
fluctuation at short object distance". It has 8 elements and 3 aspheric surfaces. The focal length
is 28.8 to 48.5 mm at f/4.12 to 5.77, with a half field of 36.9 to 24 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.12 | 36.9 | 17.8654 | 8.719 | 12.02173 |
| 2 | 37.4 | 4.88 | 30 | 11.7716 | 4.6207 | 22.23196 |
| 3 | 48.5 | 5.77 | 24 | 3.7 | 1.8759 | 33.0686 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.4521 | 1.8 | 1.4645 / 65.94 | element 1 |
| 2 | 18.5223 | 5.855 | air |  |
| 3 | 23.3072 | 3.1 | 1.84666 / 23.78 | element 2 |
| 4 | 29.8295 | d4 | air |  |
| 5 | 13.9876 | 2.319 | 1.58313 / 59.36 | element 3, asphere |
| 6 | 138.5307 | 0.984 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | -16.9663 | 0.989 | 1.7555 / 25.07 | element 4 |
| 9 | 82.1808 | 2.2 | air |  |
| 10 | 31.7916 | 3.595 | 1.6779 / 55.33 | element 5 |
| 11 | -20.6014 | 0.5 | air | asphere |
| 12 | -30.2316 | 1.493 | 1.788 / 47.38 | element 6 |
| 13 | -23.8231 | d13 | air | asphere |
| 14 | -26.3239 | 2.6 | 1.7985 / 22.6 | element 7 |
| 15 | -17.357 | 3.58 | air |  |
| 16 | -16.2542 | 1.48 | 1.816 / 46.62 | element 8 |
| 17 | -1883.4051 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 3.2894E-05 | 4.2075E-07 | 5.8006E-09 |
| 11 | 0 | 8.16E-05 | 3.552E-08 | 3.0962E-09 |
| 13 | 0 | 1.1498E-05 | 2.783E-07 | -1.6181E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 37.4 | mm | 0.15 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.022 | mm | 0.0481 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.232 | mm | 0.0889 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 33.069 | mm | 0.132 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
