# Zoom lens, 12 elements, 36.13 to 130.6 mm, f/3.6 to 8.1

- lens: US5289317A/example-4
- source: US5289317A
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.13 to 130.6
- f_number: 3.6 to 8.1
- half_field_deg: 30.9 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 12 elements and
one aspheric surface. The focal length is 36.13 to 130.6 mm at f/3.6 to 8.1, with a half field of
30.9 to 9.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d18 | d24 |
|---|---|---|---|---|---|---|
| 1 | 36.13 | 3.6 | 30.9 | 22.81 | 8.84 | 12.145258 |
| 2 | 76.09 | not given | not given | 7.15 | 4.16 | 39.816366 |
| 3 | 130.6 | 8.1 | 9.4 | 1.27 | 1.18 | 77.674151 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.79 | 1.3 | 1.7725 / 49.6 | element 1 |
| 2 | 31.74 | 3.7 | air |  |
| 3 | -134.69 | 1.3 | 1.7725 / 49.6 | element 2 |
| 4 | 28.67 | 0.15 | air |  |
| 5 | 18.86 | 4 | 1.58347 / 30.2 | element 3, asphere |
| 6 | 86.8 | d6 | air |  |
| 7 | 272 | 2.85 | 1.497 / 81.6 | element 4 |
| 8 | -30.92 | 0.16 | air |  |
| 9 | 44.19 | 3.06 | 1.51742 / 52.4 | element 5 |
| 10 | -42.15 | 1.02 | 1.84666 / 23.9 | element 6 |
| 11 | -301.92 | 0.15 | air |  |
| 12 | 13.37 | 2.7 | 1.617 / 62.8 | element 7 |
| 13 | 31.74 | 3 | air |  |
| 14 | infinity | 0.7 | air | stop |
| 15 | -107.11 | 2.04 | 1.834 / 37.2 | element 8 |
| 16 | 14.89 | 1.22 | air |  |
| 17 | 31.32 | 2.6 | 1.62045 / 38.1 | element 9 |
| 18 | -28.74 | d18 | air |  |
| 19 | -41.58 | 3 | 1.5927 / 35.3 | element 10 |
| 20 | -17.65 | 3.27 | air |  |
| 21 | -16.61 | 1.2 | 1.72916 / 54.7 | element 11 |
| 22 | -70.11 | 3.27 | air |  |
| 23 | -15.01 | 1.2 | 1.48749 / 70.2 | element 12 |
| 24 | -24.63 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.00504E-05 | -5.8775E-08 | 7.79387E-11 | -5.00224E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.13 | mm | 0.145 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 76.09 | mm | 0.304 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 130.6 | mm | 0.522 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 5 is printed as 18.26 and taken as 18.86. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
