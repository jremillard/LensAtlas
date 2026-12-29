# Zoom lens, 9 elements, 5.3 to 15.3 mm, f/3.75 to 4.1

- lens: US6101043A/example-6
- source: US6101043A
- example: Example 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.3 to 15.3
- f_number: 3.75 to 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 6
aspheric surfaces. The focal length is 5.3 to 15.3 mm at f/3.75 to 4.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.3 | 3.75 | not given | 0.6 | 6.518 | 3.328 | 0.6 | 2.479995 |
| 2 | 9.2 | 3.9 | not given | 3.95 | 3.168 | 2.36 | 1.568 | 2.52417 |
| 3 | 15.3 | 4.1 | not given | 6.618 | 0.5 | 1.783 | 2.145 | 2.551441 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.02 | 0.75 | 1.84666 / 23.82 | element 1 |
| 2 | 7.963 | 0.269 | air |  |
| 3 | 8.178 | 3.014 | 1.7725 / 49.77 | element 2 |
| 4 | 155.044 | d4 | air |  |
| 5 | 806.822 | 0.55 | 1.7725 / 49.77 | element 3 |
| 6 | 5.025 | 1.349 | air |  |
| 7 | -20.229 | 0.6 | 1.7725 / 49.77 | element 4, asphere |
| 8 | 6.666 | 0.105 | air | asphere |
| 9 | 7.156 | 1.26 | 1.84666 / 23.82 | element 5 |
| 10 | infinity | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 3.179 | 1.428 | 1.7725 / 49.77 | element 6, asphere |
| 13 | 10.09 | 0.519 | 1.84666 / 23.82 | element 7 |
| 14 | 3.914 | d14 | air | asphere |
| 15 | 6.243 | 3 | 1.51728 / 69.43 | element 8, asphere |
| 16 | -5.478 | 0.1 | air | asphere |
| 17 | -12.214 | 0.6 | 1.70146 / 27.28 | element 9 |
| 18 | 715.61 | d18 | air |  |
| 19 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -9.3462E-04 | 1.6333E-04 | -6.2263E-06 | 0 | 0 |
| 8 | 0 | -1.5378E-03 | 1.5463E-04 | -5.743E-06 | 0 | 0 |
| 12 | 0 | -3.6978E-04 | -5.0889E-04 | 3.129E-04 | -5.5754E-05 | 0 |
| 14 | 0 | 3.7389E-03 | -1.0426E-04 | 5.5997E-04 | -8.1568E-05 | 0 |
| 15 | 0 | -2.7883E-03 | -1.3786E-04 | -3.0248E-05 | 5.4205E-06 | -5.799E-07 |
| 16 | 0 | 8.1443E-04 | -1.4194E-04 | -8.0358E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.3 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 9.2 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 15.3 | mm | 0.0612 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
