# Zoom lens, 15 elements, 7.14 to 68.6 mm, f/2.33 to 3.7

- lens: US6404561B1/example-3
- source: US6404561B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.14 to 68.6
- f_number: 2.33 to 3.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens apparatus". It has 15 elements and 4
aspheric surfaces. The focal length is 7.14 to 68.6 mm at f/2.33 to 3.7. The table gives 3
positions.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d24 | d30 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.14 | 2.33 | not given | 0.9 | 30.489 | 1.898 | 0.46 | 1 | 3.691513 |
| 2 | 23.15 | 3 | not given | 30.274 | 7.35 | 3.215 | 0.321 | 7.634 | 3.70808 |
| 3 | 68.6 | 3.7 | not given | 52.572 | 0.5 | 15.554 | 9.254 | 6.206 | 3.681336 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.973 | 1.4 | 1.847 / 24.84 | element 1 |
| 2 | 61.207 | 5.961 | 1.4931 / 83.58 | element 2 |
| 3 | 856.502 | 0.1 | air |  |
| 4 | 45.555 | 4.773 | 1.4931 / 83.58 | element 3 |
| 5 | 103.248 | d5 | air |  |
| 6 | 32.565 | 1.8 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 10.16 | 6.937 | air | asphere |
| 8 | -34.736 | 1.1 | 1.71218 / 47.1 | element 5 |
| 9 | 32.109 | 0.1 | air |  |
| 10 | 23.896 | 3.352 | 1.84666 / 23.82 | element 6 |
| 11 | -113.596 | 2.273 | air |  |
| 12 | -15.197 | 1.077 | 1.4931 / 83.58 | element 7 |
| 13 | -35.767 | d13 | air |  |
| 14 | infinity | 0 | air | stop |
| 15 | 12.732 | 2.253 | 1.75847 / 50.89 | element 8 |
| 16 | -343.551 | 4.695 | air |  |
| 17 | -26.163 | 1.5 | 1.67227 / 30.69 | element 9, asphere |
| 18 | 12.288 | 0.685 | air | asphere |
| 19 | 13.47 | 2.599 | 1.48749 / 70.44 | element 10 |
| 20 | -17.432 | d20 | air |  |
| 21 | 3425.596 | 0.899 | 1.63197 / 31.41 | element 11 |
| 22 | 22.225 | 0.827 | air |  |
| 23 | -596.274 | 1.5 | 1.7545 / 51.57 | element 12 |
| 24 | -54.401 | d24 | air |  |
| 25 | 20.563 | 4.14 | 1.7545 / 51.57 | element 13 |
| 26 | -33.868 | 0.129 | air |  |
| 27 | -29.329 | 2.8 | 1.64867 / 29.97 | element 14 |
| 28 | 26.044 | 0.101 | air |  |
| 29 | 27.832 | 4.882 | 1.7985 / 22.6 | element 15 |
| 30 | 876.079 | d30 | air |  |
| 31 | infinity | 3 | 1.5168 / 64.2 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 3.4691E-06 | -7.3603E-08 | 5.3336E-10 |
| 7 | 0 | -2.3921E-05 | -2.4238E-07 | -3.7119E-09 |
| 17 | 0 | -2.9274E-04 | 7.6183E-06 | -9.5192E-08 |
| 18 | 0 | -1.22E-04 | 8.2935E-06 | -1.0737E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.14 | mm | 0.0286 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 23.15 | mm | 0.0926 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 68.6 | mm | 0.274 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
