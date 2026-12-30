# Zoom lens, 16 elements, 7.4 to 49.6 mm, f/2.88 to 3.63

- lens: US6449433B2/example-4
- source: US6449433B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.4 to 49.6
- f_number: 2.88 to 3.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 16 elements and 2
aspheric surfaces. The focal length is 7.4 to 49.6 mm at f/2.88 to 3.63. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d24 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.4 | 2.88 | not given | 1 | 22.063 | 1.81 | 1 | 2.035429 |
| 2 | 35.9 | 3.04 | not given | 32.186 | 1.444 | 6.45 | 5.337 | 2.040433 |
| 3 | 49.6 | 3.63 | not given | 36.134 | 1.3 | 1 | 17.559 | 2.041405 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.59 | 1.2 | 1.84666 / 23.82 | element 1 |
| 2 | 47.616 | 5.549 | 1.4931 / 83.58 | element 2 |
| 3 | 603.843 | 0.1 | air |  |
| 4 | 39.319 | 4.325 | 1.4931 / 83.58 | element 3 |
| 5 | 105.185 | d5 | air |  |
| 6 | 50.395 | 0.8 | 1.85 / 40.04 | element 4 |
| 7 | 8.808 | 5.35 | air |  |
| 8 | -22.935 | 0.8 | 1.85 / 40.04 | element 5 |
| 9 | 16.429 | 5.107 | 1.71736 / 29.5 | element 6 |
| 10 | -17.5 | 0.1 | air |  |
| 11 | 54.395 | 2 | 1.84506 / 23.66 | element 7, asphere |
| 12 | 1000 | 1.278 | air |  |
| 13 | -19.69 | 0.8 | 1.7545 / 51.57 | element 8 |
| 14 | -77.927 | d14 | air |  |
| 15 | infinity | 0.8 | air | stop |
| 16 | 12.783 | 2.898 | 1.85 / 40.04 | element 9 |
| 17 | 105.738 | 3.453 | air |  |
| 18 | 37.506 | 2.226 | 1.84506 / 23.66 | element 10, asphere |
| 19 | 9.939 | 1.104 | air |  |
| 20 | 12.962 | 4.135 | 1.6968 / 55.43 | element 11 |
| 21 | -8.915 | 0.8 | 1.84666 / 23.82 | element 12 |
| 22 | 26007.802 | 1.396 | air |  |
| 23 | 186.617 | 2.183 | 1.8335 / 21 | element 13 |
| 24 | -21.147 | d24 | air |  |
| 25 | 38.703 | 0.8 | 1.85 / 40.04 | element 14 |
| 26 | 13.436 | 4.085 | air |  |
| 27 | 14.114 | 1.362 | 1.8335 / 21 | element 15 |
| 28 | 18.526 | d28 | air |  |
| 29 | 16.513 | 1.967 | 1.48749 / 70.44 | element 16 |
| 30 | 44.597 | 1.479 | air |  |
| 31 | infinity | 3 | 1.5168 / 64.2 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 4.0063E-05 | 3.9528E-07 | -2.9922E-09 |
| 18 | 0 | -1.1545E-04 | -9.6168E-07 | 1.6989E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.4 | mm | 0.0296 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 35.9 | mm | 0.144 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 49.6 | mm | 0.198 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprints corrected: d14 at the second position is printed as 4.444. With 1.444 the printed focal
  length (35.9) follows and the image stays at its place. A6 of surface 18 is printed as
  "-0.96168e6"; the minus sign of the exponent is missing.
