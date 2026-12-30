# Zoom lens, 19 elements, 4.49 to 175.53 mm, f/1.65 to 4.94

- lens: US11391932B2/example-3
- source: US11391932B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.49 to 175.53
- f_number: 1.65 to 4.94
- half_field_deg: 35.48 to 1.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 19 elements and 2 aspheric surfaces. The focal length is 4.49 to 175.53 mm at
f/1.65 to 4.94, with a half field of 35.48 to 1.04 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.075 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d27 | d30 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.49 | 1.65 | 35.48 | 0.65 | 56.74 | 1.63 | 2.72 | 5.456363 |
| 2 | 61.63 | 3.1 | 2.97 | 38.37 | 8.32 | 10.08 | 4.97 | 5.481546 |
| 3 | 175.53 | 4.94 | 1.04 | 46.65 | 1.8 | 3.79 | 9.51 | 5.459099 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.74 | 1.48 | 1.804 / 46.5 | element 1 |
| 2 | 43.036 | 6.15 | 1.497 / 81.5 | element 2 |
| 3 | 3220.821 | 0.15 | air |  |
| 4 | 100.174 | 1.32 | 1.6968 / 55.5 | element 3 |
| 5 | 35.933 | 5.88 | 1.497 / 81.5 | element 4 |
| 6 | 1422.235 | 0.15 | air |  |
| 7 | 35.532 | 5.64 | 1.497 / 81.5 | element 5 |
| 8 | 820.613 | d8 | air |  |
| 9 | 100.951 | 0.72 | 1.83481 / 42.7 | element 6 |
| 10 | 8.389 | 4.09 | air |  |
| 11 | -72.599 | 0.52 | 1.7725 / 49.6 | element 7 |
| 12 | 22.292 | 2.74 | air |  |
| 13 | -16.289 | 0.51 | 1.6968 / 55.5 | element 8 |
| 14 | 604.24 | 0.1 | air |  |
| 15 | 35.832 | 3.24 | 1.85478 / 24.8 | element 9 |
| 16 | -25.369 | d16 | air |  |
| 17 | 14.535 | 5.28 | 1.497 / 81.5 | element 10 |
| 18 | 73.334 | 2.75 | air |  |
| 19 | 13.721 | 4.12 | 1.62263 / 58.2 | element 11, asphere |
| 20 | 71.195 | 0.61 | air | asphere |
| 21 | 271.349 | 0.6 | 1.74951 / 35.3 | element 12 |
| 22 | 9.233 | 4.58 | 1.497 / 81.5 | element 13 |
| 23 | -79.022 | 0.18 | air |  |
| 24 | infinity | 1.19 | air | stop |
| 25 | 19.389 | 3.43 | 1.497 / 81.5 | element 14 |
| 26 | -10.904 | 0.5 | 1.713 / 53.9 | element 15 |
| 27 | -45.906 | d27 | air |  |
| 28 | -362.66 | 1.86 | 1.95906 / 17.5 | element 16 |
| 29 | -10.888 | 0.5 | 1.91082 / 35.3 | element 17 |
| 30 | 8.215 | d30 | air |  |
| 31 | 12.173 | 3.41 | 1.60311 / 60.6 | element 18 |
| 32 | -8.067 | 0.5 | 1.84666 / 23.8 | element 19 |
| 33 | -13.841 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | -0.579054 | 1.7805E-05 | 2.7541E-07 | -1.14817E-09 | -1.14305E-11 |
| 20 | 0 | 6.61434E-05 | 9.04837E-07 | -2.13772E-08 | 1.62997E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.49 | mm | 0.018 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.46 | mm | 0.0218 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 61.63 | mm | 0.247 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.46 | mm | 0.0308 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 175.53 | mm | 0.702 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.46 | mm | 0.0878 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
