# Zoom lens, 9 elements, 5.2 to 15 mm, f/2.8 to 4.1

- lens: US5969878A/example-3
- source: US5969878A
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 15
- f_number: 2.8 to 4.1
- half_field_deg: 33 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 5.2 to 15 mm at f/2.8 to 4.1, with a half field of 33 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 2.8 | 33 | 17.29 | 0.65 | 1 | 5.11047 |
| 2 | 8.8 | not given | not given | 7.38 | 5.25 | 1.18 | 5.115222 |
| 3 | 15 | 4.1 | 12 | 1.6 | 13.79 | 1.07 | 5.114161 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.203 | 1.54 | 1.6968 / 55.46 | element 1 |
| 2 | 6.333 | 2.42 | air |  |
| 3 | -90.86 | 0.8 | 1.6968 / 55.46 | element 2 |
| 4 | 10.036 | 1.85 | air |  |
| 5 | 18.928 | 1.19 | 1.82027 / 29.7 | element 3, asphere |
| 6 | -217.502 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 7.841 | 1.57 | 1.62299 / 58.12 | element 4, asphere |
| 9 | 62.256 | 0.1 | air |  |
| 10 | 7.121 | 1.5 | 1.62299 / 58.12 | element 5 |
| 11 | 8.038 | 1.06 | air |  |
| 12 | 19.797 | 1.51 | 1.84666 / 23.78 | element 6 |
| 13 | 5.739 | 1.13 | air |  |
| 14 | 70.922 | 1.21 | 1.48749 / 70.44 | element 7 |
| 15 | -12.184 | 0.11 | air |  |
| 16 | 8.647 | 1.28 | 1.48749 / 70.44 | element 8 |
| 17 | 23.057 | d17 | air |  |
| 18 | 17.015 | 1.11 | 1.48749 / 70.44 | element 9 |
| 19 | -615.325 | d19 | air |  |
| 20 | infinity | 2 | 1.5168 / 64.2 |  |
| 21 | infinity | 1.1 | 1.54072 / 47.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 1.42417 | 1.81723E-04 | -7.19447E-06 | 5.75794E-07 | -1.44505E-08 |
| 8 | -0.76096 | -2.70796E-06 | 1.22371E-06 | -2.21855E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 8.8 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 15 | mm | 0.06 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the asphere with "1 - k" under the root, and calls k the conical constant. K is
  taken as the usual conic constant.
