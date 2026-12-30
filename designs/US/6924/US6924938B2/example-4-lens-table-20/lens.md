# Zoom lens, 12 elements, 7.7 to 33.113 mm

- lens: US6924938B2/example-4-lens-table-20
- source: US6924938B2
- example: Example 4 lens table 20, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.7 to 33.113
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and mobile information
terminal". It has 12 elements and 5 aspheric surfaces. The focal length is 7.7 to 33.113 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.7 | not given | not given | 1 | 12.913 | 7.359 | 1.656 | 2.268 | 3.076205 |
| 2 | 15.251 | not given | not given | 6.989 | 6.905 | 3.623 | 3.915 | 3.363 | 3.464052 |
| 3 | 33.113 | not given | not given | 12.816 | 1.077 | 1 | 4.68 | 4.721 | 3.927513 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.036 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 19.769 | 1.966 | 1.62041 / 60.34 | element 2 |
| 3 | 30.362 | 0.1 | air |  |
| 4 | 17.339 | 3.019 | 1.72916 / 54.67 | element 3, asphere |
| 5 | 195.185 | d5 | air |  |
| 6 | 230.407 | 0.8 | 1.834 / 37.34 | element 4, asphere |
| 7 | 6.777 | 2.937 | air |  |
| 8 | -19.058 | 0.8 | 1.48749 / 70.44 | element 5 |
| 9 | 8.914 | 1.92 | 1.80518 / 25.46 | element 6 |
| 10 | 54.357 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 12.162 | 1.361 | 1.48749 / 70.44 | element 7, asphere |
| 13 | 58.506 | d13 | air |  |
| 14 | 11.347 | 2.84 | 1.48749 / 70.44 | element 8, asphere |
| 15 | -16.632 | 0.798 | air |  |
| 16 | 14.766 | 0.8 | 1.923 / 20.9 | element 9 |
| 17 | 8.792 | 2.289 | 1.487 / 70.4 | element 10 |
| 18 | 20 | 1.239 | 1.603 / 38 | element 11 |
| 19 | 7.317 | d19 | air |  |
| 20 | 9.728 | 3.929 | 1.48749 / 70.44 | element 12, asphere |
| 21 | 36.166 | d21 | air |  |
| 22 | infinity | 0.927 | 1.54892 / 69.31 |  |
| 23 | infinity | 0.8 | air |  |
| 24 | infinity | 0.5 | 1.5 / 64 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.251 | -2.763E-06 | -6.163E-09 | -1.076E-10 | 3.02E-13 |
| 6 | 969.687 | 5.595E-05 | -3.115E-07 | -4.985E-09 | 1.574E-12 |
| 12 | -2.608 | 8.857E-05 | -2.893E-06 | 1.041E-07 | -2.967E-09 |
| 14 | -1.71 | -9.767E-05 | 8.163E-07 | -4.625E-08 | 7.683E-10 |
| 20 | -0.634 | 1.945E-05 | -1.746E-06 | 1.143E-07 | -9.014E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.7 | mm | 0.051 | printed | lens table of Example 4 lens table 20 in text.md |
| f_2 | focal length | position 2 | 15.251 | mm | 0.061 | printed | lens table of Example 4 lens table 20 in text.md |
| f_3 | focal length | position 3 | 33.113 | mm | 0.132 | printed | lens table of Example 4 lens table 20 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text gives the ranges of example 3 for the focal length, F-number and field of this lens. They
  do not belong to it, so they are left out.
- The last air space d21 cannot be right as printed: with it the image moves by some millimetres
  against the filter while zooming. The sum of d14 or d13, d19, d21 and the distance to the image is
  the same at all positions, so only the split between d21 and the last distance is wrong. The focal
  lengths do not depend on it.
