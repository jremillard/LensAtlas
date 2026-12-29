# Zoom lens, 11 elements, 5.4 to 31 mm, f/2.91 to 3.69

- lens: US6404561B1/example-2
- source: US6404561B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.4 to 31
- f_number: 2.91 to 3.69
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens apparatus". It has 11 elements and 4
aspheric surfaces. The focal length is 5.4 to 31 mm at f/2.91 to 3.69. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.4 | 2.91 | not given | 0.85 | 15.836 | 3.033 | 3.65 | 2.44055 |
| 2 | 13.9 | 3.42 | not given | 10.983 | 6.454 | 0.7 | 6.938 | 2.425504 |
| 3 | 31 | 3.69 | not given | 18.82 | 1.5 | 0.3 | 8.58 | 2.404317 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.137 | 1.1 | 1.80518 / 25.43 | element 1 |
| 2 | 27.581 | 5 | 1.4931 / 83.58 | element 2 |
| 3 | -105.275 | 0.1 | air |  |
| 4 | 20.146 | 2.667 | 1.781 / 44.55 | element 3 |
| 5 | 36.805 | d5 | air |  |
| 6 | 24.459 | 0.75 | 1.7545 / 51.57 | element 4 |
| 7 | 5.771 | 3.683 | air |  |
| 8 | -13.089 | 0.65 | 1.618 / 63.39 | element 5 |
| 9 | 14.445 | 0.5 | air |  |
| 10 | 12.512 | 2.455 | 1.84506 / 23.66 | element 6, asphere |
| 11 | 90.973 | d11 | air | asphere |
| 12 | infinity | 1 | air | stop |
| 13 | 40.325 | 2.093 | 1.72916 / 54.67 | element 7 |
| 14 | -9.013 | 0.7 | 1.85 / 40.04 | element 8 |
| 15 | -39.711 | d15 | air |  |
| 16 | 6.951 | 3.5 | 1.58913 / 61.11 | element 9 |
| 17 | 65.236 | 1.589 | air |  |
| 18 | 1136.648 | 1.709 | 1.84506 / 23.66 | element 10, asphere |
| 19 | 11.961 | 1.2 | air | asphere |
| 20 | 8.223 | 2.65 | 1.48749 / 70.44 | element 11 |
| 21 | 144.688 | d21 | air |  |
| 22 | infinity | 3 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 1.0832E-04 | -1.6138E-06 | -1.8581E-07 |
| 11 | 0 | 9.5767E-05 | -7.2129E-07 | -2.0064E-07 |
| 18 | 0 | 7.0719E-04 | -2.8509E-05 | 8.5712E-08 |
| 19 | 0 | 1.6595E-03 | -3.3283E-06 | 5.2834E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.4 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 13.9 | mm | 0.0556 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 31 | mm | 0.124 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
