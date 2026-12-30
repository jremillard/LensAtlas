# Zoom lens, 11 elements, 16.146 to 53.852 mm, f/3.59 to 5.93

- lens: US8705180B2/embodiment-1
- source: US8705180B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.146 to 53.852
- f_number: 3.59 to 5.93
- half_field_deg: 42.8 to 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, imaging device and information
device". It has 11 elements and 6 aspheric surfaces. The focal length is 16.146 to 53.852 mm at
f/3.59 to 5.93, with a half field of 42.8 to 14.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d17 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.146 | 3.59 | 42.8 | 0.43999 | 2.90306 | 17.67216 | 5.29575 | 27.52876 | 0.500004 |
| 2 | 29.487 | not given | not given | 6.06511 | 3.44128 | 7.91475 | 2.7518 | 40.70828 | 0.499977 |
| 3 | 53.852 | 5.93 | 14.5 | 16.38637 | 4.32097 | 2.59996 | 1.65 | 54.51902 | 0.49993 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.22784 | 1.3 | 1.84666 / 23.78 | element 1 |
| 2 | 25.43981 | 5.58108 | 1.6968 / 55.53 | element 2 |
| 3 | 161.9573 | d3 | air |  |
| 4 | 66.68463 | 0.97007 | 2.001 / 29.13 | element 3 |
| 5 | 10.93 | 6.3183 | air |  |
| 6 | -29.18377 | 0.8 | 1.6935 / 53.18 | element 4, asphere |
| 7 | 26.19043 | 0.09955 | air | asphere |
| 8 | 25.80601 | 4.24896 | 1.84666 / 23.78 | element 5 |
| 9 | -27.6306 | d9 | air |  |
| 10 | -20.24167 | 0.8 | 1.603 / 65.44 | element 6 |
| 11 | -50.23484 | d11 | air |  |
| 12 | infinity | 1.45001 | air | stop |
| 13 | 15.31467 | 3.43574 | 1.51633 / 64.06 | element 7, asphere |
| 14 | -38.17926 | 0.1 | air | asphere |
| 15 | 21.44923 | 3.9318 | 1.53172 / 48.84 | element 8 |
| 16 | -17.87906 | 1.45 | 1.834 / 37.16 | element 9 |
| 17 | 19.58694 | d17 | air |  |
| 18 | 19.29863 | 4.94809 | 1.58913 / 61.15 | element 10, asphere |
| 19 | -19.58674 | 0.23493 | air | asphere |
| 20 | 48.01352 | 0.80173 | 1.90366 / 31.32 | element 11 |
| 21 | 16.49362 | d21 | air |  |
| 22 | infinity | 0.7 | 1.5377 / 66.6 |  |
| 23 | infinity | 1.5 | air |  |
| 24 | infinity | 0.7 | 1.5 / 64 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.12571E-05 | 1.21899E-07 | 2.76874E-09 | -4.516E-11 | 1.38009E-13 |
| 7 | 0 | -4.98762E-05 | 3.0271E-07 | -1.83352E-09 | -4.9553E-12 | 0 |
| 13 | 0 | -2.23034E-05 | -3.30061E-08 | 1.96596E-09 | -4.33079E-11 | 0 |
| 14 | 0 | -6.86789E-06 | 1.59127E-07 | -8.05125E-10 | -2.46291E-11 | 0 |
| 18 | -4.76959 | -2.06414E-06 | -1.71695E-07 | -2.33143E-09 | 6.08643E-12 | 0 |
| 19 | 0.25043 | 3.72591E-05 | -4.11291E-08 | -2.02648E-09 | 3.86766E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.146 | mm | 0.0646 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 29.487 | mm | 0.118 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 53.852 | mm | 0.215 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
