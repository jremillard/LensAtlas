# Zoom lens, 9 elements, 5.2 to 14.99 mm, f/2.8 to 4.1

- lens: US5969878A/example-1
- source: US5969878A
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 14.99
- f_number: 2.8 to 4.1
- half_field_deg: 33 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 5.2 to 14.99 mm at f/2.8 to 4.1, with a half field of 33 to
12 degrees. The table gives 3 positions.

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
| 1 | 5.2 | 2.8 | 33 | 18.14 | 0.6 | 1 | 5.322992 |
| 2 | 8.8 | not given | not given | 7.76 | 5.31 | 1.11 | 5.318807 |
| 3 | 14.99 | 4.1 | 12 | 1.6 | 13.63 | 1.18 | 5.320259 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.161 | 2.37 | 1.6968 / 55.46 | element 1 |
| 2 | 6.633 | 2.39 | air |  |
| 3 | -225.404 | 0.8 | 1.6968 / 55.46 | element 2 |
| 4 | 9.846 | 1.88 | air |  |
| 5 | 18.316 | 1.2 | 1.82027 / 29.7 | element 3, asphere |
| 6 | -851.455 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 9.189 | 1.45 | 1.6935 / 53.2 | element 4, asphere |
| 9 | 66.74 | 0.1 | air |  |
| 10 | 6.77 | 1.34 | 1.60311 / 60.69 | element 5 |
| 11 | 8.572 | 1.2 | air |  |
| 12 | 23.789 | 1.63 | 1.84666 / 23.78 | element 6 |
| 13 | 5.961 | 1.24 | air |  |
| 14 | -68.28 | 1.14 | 1.48749 / 70.44 | element 7 |
| 15 | -11.535 | 0.1 | air |  |
| 16 | 9.699 | 1.37 | 1.48749 / 70.44 | element 8 |
| 17 | 100.231 | d17 | air |  |
| 18 | 15.312 | 1.16 | 1.48749 / 70.44 | element 9 |
| 19 | 149.289 | d19 | air |  |
| 20 | infinity | 2 | 1.5168 / 64.2 |  |
| 21 | infinity | 1.1 | 1.54072 / 47.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 1.31712 | 1.61687E-04 | -5.24932E-06 | 4.02803E-07 | -9.24138E-09 |
| 8 | -0.73713 | -6.46089E-06 | -3.23545E-07 | 4.89215E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 8.8 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 14.99 | mm | 0.06 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the asphere with "1 - k" under the root, and calls k the conical constant. K is
  taken as the usual conic constant.
