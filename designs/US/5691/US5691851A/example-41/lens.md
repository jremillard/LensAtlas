# Zoom lens, 15 elements, 29 to 100.96 mm, f/3.12 to 8.2

- lens: US5691851A/example-41
- source: US5691851A
- example: Example 41, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 100.96
- f_number: 3.12 to 8.2
- half_field_deg: 36.75 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements and one
aspheric surface. The focal length is 29 to 100.96 mm at f/3.12 to 8.2, with a half field of 36.75
to 12.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.12 | 36.75 | 8.5 | 1.8 | 4.8 | 11.84 | 6.779524 |
| 2 | 53.69 | not given | not given | 4.97 | 5.6 | 2.91 | 4.63 | 26.895862 |
| 3 | 100.96 | 8.2 | 12.1 | 1.04 | 7.89 | 0.78 | 1.2 | 60.456685 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -297.03 | 1.3 | 1.77259 / 49.6 | element 1 |
| 2 | 29.39 | 1.13 | air |  |
| 3 | 47.46 | 1.2 | 1.69679 / 55.5 | element 2 |
| 4 | 25.11 | 0.3 | air |  |
| 5 | 25.73 | 2.5 | 1.80518 / 25.4 | element 3 |
| 6 | 53.07 | d6 | air |  |
| 7 | 26.63 | 1 | 1.84665 / 23.8 | element 4 |
| 8 | 15.07 | 2.9 | 1.48749 / 70.2 | element 5 |
| 9 | 128.19 | 0.2 | air |  |
| 10 | 17.88 | 2.6 | 1.60311 / 60.7 | element 6 |
| 11 | -148.99 | d11 | air |  |
| 12 | -25.44 | 1 | 1.71999 / 50.3 | element 7 |
| 13 | 23.54 | 2.5 | 1.68893 / 31.1 | element 8 |
| 14 | -100.91 | d14 | air |  |
| 15 | infinity | 1.1 | air | stop |
| 16 | -66.17 | 0.8 | 1.48749 / 70.2 | element 9 |
| 17 | 20.3 | 2.68 | 1.78589 / 44.2 | element 10 |
| 18 | -24.52 | 0.21 | air |  |
| 19 | 206.69 | 4.16 | 1.48749 / 70.2 | element 11 |
| 20 | -13.39 | 1.1 | 1.80518 / 25.4 | element 12 |
| 21 | -44.24 | d21 | air | asphere |
| 22 | -68.32 | 2.56 | 1.84665 / 23.8 | element 13 |
| 23 | -26.63 | 0.2 | air |  |
| 24 | -29.94 | 1.3 | 1.804 / 46.6 | element 14 |
| 25 | -281.2 | 3.2 | air |  |
| 26 | -22.29 | 1.5 | 1.77249 / 49.6 | element 15 |
| 27 | 2631.38 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 21 | -5.761 | 1.538E-05 | 8.104E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 41 in text.md |
| f_2 | focal length | position 2 | 53.69 | mm | 0.215 | printed | lens table of Example 41 in text.md |
| f_3 | focal length | position 3 | 100.96 | mm | 0.51 | printed | lens table of Example 41 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- D10 is printed as ".2.60" and read as 2.60. With it all three printed focal lengths follow.
- The table gives 101.42 at the last position, 0.46 percent more than printed.
