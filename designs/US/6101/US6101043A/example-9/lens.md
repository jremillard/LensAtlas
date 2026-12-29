# Zoom lens, 11 elements, 5.1 to 48.7 mm, f/2.82 to 4.1

- lens: US6101043A/example-9
- source: US6101043A
- example: Example 9, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 48.7
- f_number: 2.82 to 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 11 elements and 6
aspheric surfaces. The focal length is 5.1 to 48.7 mm at f/2.82 to 4.1. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.82 | not given | 0.5 | 12.67 | 5.59 | 1.18 | 2.301542 |
| 2 | 16 | 3.63 | not given | 13.31 | 5.178 | 1.65 | 5.12 | 2.296579 |
| 3 | 48.7 | 4.1 | not given | 23.516 | 0.5 | 0.2 | 6.57 | 2.307906 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.825 | 0.8 | 1.84666 / 23.82 | element 1 |
| 2 | 24.649 | 2.772 | 1.4931 / 83.58 | element 2 |
| 3 | -463.265 | 0.1 | air |  |
| 4 | 22.909 | 1.91 | 1.48749 / 70.44 | element 3 |
| 5 | 55.909 | d5 | air |  |
| 6 | 69.207 | 0.7 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 8.157 | 3.891 | air | asphere |
| 8 | -7.863 | 0.6 | 1.7725 / 49.77 | element 5 |
| 9 | 11.112 | 0.137 | air |  |
| 10 | 12.158 | 1.142 | 1.84666 / 23.82 | element 6 |
| 11 | -26.794 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 5.8 | 1.862 | 1.59148 / 59.6 | element 7, asphere |
| 14 | 796.451 | 0.1 | air | asphere |
| 15 | 8.439 | 0.5 | 1.84666 / 23.82 | element 8 |
| 16 | 5.171 | d16 | air |  |
| 17 | 5.002 | 2.912 | 1.48749 / 70.44 | element 9 |
| 18 | -19.633 | 0.1 | air |  |
| 19 | 7.476 | 0.72 | 1.84963 / 40.07 | element 10, asphere |
| 20 | 3.658 | 0.5 | air | asphere |
| 21 | 4.899 | 2.295 | 1.49659 / 68.88 | element 11 |
| 22 | 6.256 | d22 | air |  |
| 23 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.4989E-04 | 2.955E-06 | -3.9655E-08 | 0 |
| 7 | 0 | 2.6226E-04 | 1.2936E-05 | 4.0863E-07 | 0 |
| 13 | 0 | -6.4004E-04 | -2.0905E-05 | 1.424E-07 | -1.7189E-07 |
| 14 | 0 | -3.0103E-04 | -7.4213E-06 | -1.0894E-06 | -1.0624E-07 |
| 19 | 0 | -4.7646E-03 | 1.8766E-04 | -1.0271E-05 | 2.2819E-07 |
| 20 | 0 | -5.3163E-03 | 2.2027E-04 | -1.3269E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 48.7 | mm | 0.195 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
