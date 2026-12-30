# Zoom lens, 19 elements, 5.11 to 153.22 mm, f/1.65 to 4.93

- lens: US11391932B2/example-8
- source: US11391932B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.11 to 153.22
- f_number: 1.65 to 4.93
- half_field_deg: 32.07 to 1.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 19 elements and 2 aspheric surfaces. The focal length is 5.11 to 153.22 mm at
f/1.65 to 4.93, with a half field of 32.07 to 1.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d16 | d17 | d27 | d30 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.11 | 1.65 | 32.07 | 0.65 | 42.61 | 6.25 | 8.44 | 2.18 | 5.382126 |
| 2 | 44.37 | 3.1 | 4.13 | 34.11 | 9.15 | 1.83 | 9.84 | 5.2 | 5.380254 |
| 3 | 153.22 | 4.93 | 1.2 | 41.46 | 1.8 | 2.1 | 2.59 | 12.17 | 5.364683 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 217.866 | 1.47 | 1.804 / 46.5 | element 1 |
| 2 | 42.798 | 7.16 | 1.43875 / 94.7 | element 2 |
| 3 | -173.217 | 0.15 | air |  |
| 4 | 71.135 | 1.33 | 1.6968 / 55.5 | element 3 |
| 5 | 50.173 | 4.64 | 1.497 / 81.5 | element 4 |
| 6 | -970.325 | 0.15 | air |  |
| 7 | 36.504 | 5.48 | 1.497 / 81.5 | element 5 |
| 8 | 10848.037 | d8 | air |  |
| 9 | 71.676 | 0.73 | 1.804 / 46.5 | element 6 |
| 10 | 8.753 | 3.52 | air |  |
| 11 | -687.005 | 0.55 | 1.804 / 46.5 | element 7 |
| 12 | 19.289 | 3.08 | air |  |
| 13 | -14.702 | 0.55 | 1.6968 / 55.5 | element 8 |
| 14 | -31.854 | 0.1 | air |  |
| 15 | 31.397 | 3.35 | 1.85478 / 24.8 | element 9 |
| 16 | -38.207 | d16 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 22.932 | 1.37 | 1.497 / 81.5 | element 10 |
| 19 | 38.261 | 9.59 | air |  |
| 20 | 36.729 | 4.49 | 1.58313 / 59.4 | element 11, asphere |
| 21 | -22.288 | 0.55 | air | asphere |
| 22 | -21.07 | 0.6 | 1.74951 / 35.3 | element 12 |
| 23 | 41.308 | 4.37 | 1.497 / 81.5 | element 13 |
| 24 | -26.538 | 0.15 | air |  |
| 25 | 22.444 | 4.49 | 1.497 / 81.5 | element 14 |
| 26 | -16.225 | 0.5 | 1.6968 / 55.5 | element 15 |
| 27 | -22.452 | d27 | air |  |
| 28 | 33.84 | 0.85 | 1.95906 / 17.5 | element 16 |
| 29 | -328.347 | 0.5 | 1.91082 / 35.3 | element 17 |
| 30 | 7.117 | d30 | air |  |
| 31 | 10.849 | 3.65 | 1.60311 / 60.6 | element 18 |
| 32 | -14.415 | 0.5 | 1.80518 / 25.4 | element 19 |
| 33 | -21.267 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | -0.284359 | -1.71831E-05 | -5.22903E-07 | 9.41514E-09 | -3.89442E-11 |
| 21 | 0 | 4.20313E-05 | -5.69056E-07 | 1.20174E-08 | -5.57479E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.11 | mm | 0.0204 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.39 | mm | 0.0216 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 44.37 | mm | 0.177 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.39 | mm | 0.0222 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 153.22 | mm | 0.613 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.39 | mm | 0.0766 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
