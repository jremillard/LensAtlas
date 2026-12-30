# Zoom lens, 19 elements, 4.45 to 173.79 mm, f/1.65 to 4.93

- lens: US11391932B2/example-6
- source: US11391932B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.45 to 173.79
- f_number: 1.65 to 4.93
- half_field_deg: 35.75 to 1.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 19 elements and 2 aspheric surfaces. The focal length is 4.45 to 173.79 mm at
f/1.65 to 4.93, with a half field of 35.75 to 1.05 degrees. The table gives 3 positions.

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
| 1 | 4.45 | 1.65 | 35.75 | 0.65 | 47.8 | 9.25 | 2.59 | 2.91 | 5.394069 |
| 2 | 51.45 | 3.1 | 3.56 | 38.37 | 10.08 | 2 | 9.35 | 3.4 | 5.39984 |
| 3 | 173.79 | 4.93 | 1.05 | 46.65 | 1.8 | 1.4 | 2.59 | 10.76 | 5.419865 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.826 | 1.51 | 1.804 / 46.5 | element 1 |
| 2 | 35.94 | 6.51 | 1.497 / 81.5 | element 2 |
| 3 | 343.944 | 0.15 | air |  |
| 4 | 133.151 | 5.8 | 1.497 / 81.5 | element 3 |
| 5 | -57.561 | 1.33 | 1.6968 / 55.5 | element 4 |
| 6 | -295.923 | 0.15 | air |  |
| 7 | 41.222 | 5.34 | 1.497 / 81.5 | element 5 |
| 8 | -292.545 | d8 | air |  |
| 9 | 72.06 | 0.74 | 1.804 / 46.5 | element 6 |
| 10 | 8.646 | 3.4 | air |  |
| 11 | 775.627 | 0.54 | 1.804 / 46.5 | element 7 |
| 12 | 14.069 | 2.97 | air |  |
| 13 | -18.139 | 0.52 | 1.6968 / 55.5 | element 8 |
| 14 | 287.172 | 0.1 | air |  |
| 15 | 27.798 | 2.88 | 1.85478 / 24.8 | element 9 |
| 16 | -30.353 | d16 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 14.558 | 6.08 | 1.497 / 81.5 | element 10 |
| 19 | 98.73 | 2.29 | air |  |
| 20 | 14.043 | 4.5 | 1.58313 / 59.4 | element 11, asphere |
| 21 | 406.552 | 0.57 | air | asphere |
| 22 | -141.431 | 0.6 | 1.74951 / 35.3 | element 12 |
| 23 | 9.556 | 3.71 | 1.497 / 81.5 | element 13 |
| 24 | 162.706 | 0.15 | air |  |
| 25 | 22.614 | 3.97 | 1.497 / 81.5 | element 14 |
| 26 | -9.625 | 0.5 | 1.6968 / 55.5 | element 15 |
| 27 | -21.567 | d27 | air |  |
| 28 | 225.92 | 1.16 | 1.95906 / 17.5 | element 16 |
| 29 | -14.988 | 0.5 | 1.91082 / 35.3 | element 17 |
| 30 | 8.11 | d30 | air |  |
| 31 | 10.728 | 4.33 | 1.60311 / 60.6 | element 18 |
| 32 | -9 | 0.5 | 1.84666 / 23.8 | element 19 |
| 33 | -15.486 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | -0.550019 | 2.40822E-05 | 2.87928E-07 | -9.88549E-10 | 5.23254E-12 |
| 21 | 0 | 1.09841E-04 | 2.10729E-07 | -3.80546E-09 | 9.76502E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.45 | mm | 0.0178 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.39 | mm | 0.0216 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 51.45 | mm | 0.206 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.39 | mm | 0.0257 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 173.79 | mm | 0.695 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.39 | mm | 0.0869 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
