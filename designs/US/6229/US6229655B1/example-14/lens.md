# Zoom lens, 8 elements, 5.4 to 13.5 mm, f/2.08 to 3.6

- lens: US6229655B1/example-14
- source: US6229655B1
- example: Example 14, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.4 to 13.5
- f_number: 2.08 to 3.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 3
aspheric surfaces. The focal length is 5.4 to 13.5 mm at f/2.08 to 3.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.4 | 2.08 | not given | 9.731 | 1 | 2.914 | 3.014561 |
| 2 | 7.5 | 2.48 | not given | 5.843 | 5.31 | 2.385 | 3.005991 |
| 3 | 13.5 | 3.6 | not given | 1.5 | 15.247 | 0.717 | 3.01072 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.018 | 0.65 | 1.74388 | element 1 |
| 2 | 6.286 | 1.79 | air |  |
| 3 | 17.191 | 1.4 | 1.5251 / 56.38 | element 2, asphere |
| 4 | 5.77 | 0.907 | air |  |
| 5 | 6.726 | 1.953 | 1.84666 / 23.82 | element 3 |
| 6 | 10.531 | d6 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 6.489 | 1.774 | 1.85 / 40.04 | element 4 |
| 9 | 52.968 | 0.665 | air |  |
| 10 | -31.304 | 0.6 | 1.77185 / 23.46 | element 5 |
| 11 | 6.642 | 0.4 | air |  |
| 12 | 11.19 | 2.101 | 1.5251 / 56.38 | element 6, asphere |
| 13 | -9.334 | d13 | air |  |
| 14 | -10.861 | 1.2 | 1.5834 / 30.23 | element 7 |
| 15 | 16.708 | 0.1 | air | asphere |
| 16 | 12.354 | 2.934 | 1.84353 / 40.59 | element 8 |
| 17 | -10.876 | d17 | air |  |
| 18 | infinity | 3.4 | 1.54426 / 69.6 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 2.8799E-04 | 4.0089E-06 | 1.4823E-07 |
| 12 | 0 | -6.2816E-04 | -2.2891E-05 | 4.2945E-07 |
| 15 | 0 | 6.013E-04 | -4.2374E-06 | 1.1268E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.4 | mm | 0.051 | printed | lens table of Example 14 in text.md |
| f_2 | focal length | position 2 | 7.5 | mm | 0.037 | printed | lens table of Example 14 in text.md |
| f_3 | focal length | position 3 | 13.5 | mm | 0.068 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
