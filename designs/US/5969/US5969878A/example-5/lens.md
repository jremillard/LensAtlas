# Zoom lens, 9 elements, 5.3 to 15.6 mm, f/2.8 to 4.1

- lens: US5969878A/example-5
- source: US5969878A
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.3 to 15.6
- f_number: 2.8 to 4.1
- half_field_deg: 32.7 to 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 5.3 to 15.6 mm at f/2.8 to 4.1, with a half field of 32.7 to
11.5 degrees. The table gives 3 positions.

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
| 1 | 5.3 | 2.8 | 32.7 | 16.29 | 1.15 | 1 | 5.10122 |
| 2 | 8.8 | not given | not given | 7.13 | 5.3 | 1.61 | 5.096468 |
| 3 | 15.6 | 4.1 | 11.5 | 1.6 | 15.64 | 1.23 | 5.106043 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.752 | 0.8 | 1.6968 / 55.46 | element 1 |
| 2 | 6.487 | 2.37 | air |  |
| 3 | -247.64 | 0.8 | 1.6968 | element 2 |
| 4 | 9.847 | 1.43 | air |  |
| 5 | 14.212 | 1.3 | 1.82027 / 29.7 | element 3, asphere |
| 6 | 119.878 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 10.15 | 1.48 | 1.58313 / 59.46 | element 4, asphere |
| 9 | infinity | 0.1 | air |  |
| 10 | 5.705 | 1.09 | 1.6935 / 50.79 | element 5 |
| 11 | 6.867 | 1.77 | air |  |
| 12 | 14.552 | 0.8 | 1.84666 / 23.78 | element 6 |
| 13 | 5.423 | 1.2 | air |  |
| 14 | 19.326 | 1.4 | 1.48749 / 70.44 | element 7 |
| 15 | -13.107 | 0.1 | air |  |
| 16 | 6.626 | 1.13 | 1.48749 / 70.44 | element 8 |
| 17 | 8.101 | d17 | air |  |
| 18 | 21.274 | 1.18 | 1.48749 / 70.44 | element 9 |
| 19 | -52.058 | d19 | air |  |
| 20 | infinity | 2 | 1.5168 / 64.2 |  |
| 21 | infinity | 1.1 | 1.54072 / 47.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0.90292 | 1.29148E-04 | -3.20515E-06 | 2.417E-07 | -5.44885E-09 |
| 8 | -0.60047 | 9.4783E-06 | -3.25212E-05 | 3.91974E-06 | -1.67937E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.3 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 8.8 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 15.6 | mm | 0.0624 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Added after a second look at the text: the aspheric terms that the first reading had lost (surface
  5: A6, A8, A10).
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the asphere with "1 - k" under the root, and calls k the conical constant. K is
  taken as the usual conic constant.
- K of surface 8 is -0.60047, as printed.
