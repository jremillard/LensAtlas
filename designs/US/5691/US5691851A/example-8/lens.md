# Zoom lens, 14 elements, 35 to 115.28 mm, f/3.9 to 7.9

- lens: US5691851A/example-8
- source: US5691851A
- example: Example 8, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 115.28
- f_number: 3.9 to 7.9
- half_field_deg: 31.7 to 10.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements and one
aspheric surface. The focal length is 35 to 115.28 mm at f/3.9 to 7.9, with a half field of 31.7 to
10.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 | d10 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35 | 3.9 | 31.7 | 1.12 | 7.85 | 2.87 | 14.78 | 5.680161 |
| 2 | 62.21 | not given | not given | 3.95 | 5.02 | 14.95 | 6.57 | 23.224154 |
| 3 | 115.28 | 7.9 | 10.65 | 7.44 | 1.53 | 31.69 | 0.86 | 47.151781 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -118.09 | 3 | 1.48749 / 70.2 | element 1 |
| 2 | -60.06 | d2 | air |  |
| 3 | -58.51 | 2.4 | 1.74077 / 27.8 | element 2 |
| 4 | -61.41 | 1.5 | 1.60311 / 60.7 | element 3 |
| 5 | 38.15 | d5 | air |  |
| 6 | 34.34 | 1.2 | 1.84666 / 23.8 | element 4 |
| 7 | 27.04 | 3.2 | 1.48749 / 70.2 | element 5 |
| 8 | -319.69 | 0.15 | air |  |
| 9 | 45.6 | 2.8 | 1.6516 / 58.5 | element 6 |
| 10 | -166.18 | d10 | air |  |
| 11 | -20.7 | 1 | 1.64769 / 33.8 | element 7 |
| 12 | -62.94 | 1.1 | air |  |
| 13 | infinity | 1.1 | air | stop |
| 14 | 6539.41 | 0.85 | 1.48749 / 70.2 | element 8 |
| 15 | 48.84 | 2.18 | 1.84666 / 23.8 | element 9 |
| 16 | -45.73 | 6.59 | air |  |
| 17 | 51.35 | 1.1 | 1.84666 / 23.8 | element 10 |
| 18 | 13.56 | 6 | 1.58313 / 59.4 | element 11 |
| 19 | -31.86 | d19 | air | asphere |
| 20 | -39.44 | 3.8 | 1.84666 / 23.8 | element 12 |
| 21 | -20.59 | 0.15 | air |  |
| 22 | -26.82 | 1.4 | 1.7432 / 49.3 | element 13 |
| 23 | -184.23 | 3.83 | air |  |
| 24 | -25.14 | 1.6 | 1.72 / 50.3 | element 14 |
| 25 | 3454.63 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | -0.196 | 5.69E-06 | 2.67E-08 | -6.8E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 62.21 | mm | 0.249 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 115.28 | mm | 0.461 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 10 is printed as 166.18 and taken as -166.18. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
