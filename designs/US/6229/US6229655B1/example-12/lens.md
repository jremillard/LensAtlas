# Zoom lens, 7 elements, 5.4 to 12 mm, f/2.55 to 3.6

- lens: US6229655B1/example-12
- source: US6229655B1
- example: Example 12, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.4 to 12
- f_number: 2.55 to 3.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 3
aspheric surfaces. The focal length is 5.4 to 12 mm at f/2.55 to 3.6. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 5.4 | 2.55 | not given | 15.531 | 1 | 2.038403 |
| 2 | 8 | 2.95 | not given | 7.207 | 3.334 | 2.043049 |
| 3 | 12 | 3.6 | not given | 1.5 | 6.995 | 1.99964 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.355 | 0.65 | 1.48749 / 70.44 | element 1 |
| 2 | 9.616 | 1.136 | air |  |
| 3 | 15.072 | 1.4 | 1.5251 / 56.38 | element 2, asphere |
| 4 | 6.352 | 1.939 | air |  |
| 5 | 8.584 | 2.06 | 1.84877 / 32.01 | element 3 |
| 6 | 12.547 | d6 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 5.666 | 3.346 | 1.7545 / 51.57 | element 4 |
| 9 | -8.847 | 0.1 | air |  |
| 10 | -7.39 | 0.6 | 1.5834 / 30.23 | element 5 |
| 11 | 4.818 | 0.4 | air |  |
| 12 | 6.048 | 2.459 | 1.5251 / 56.38 | element 6, asphere |
| 13 | 9.906 | d13 | air |  |
| 14 | 11.941 | 1.979 | 1.5251 / 56.38 | element 7 |
| 15 | -29.235 | 0.5 | air | asphere |
| 16 | infinity | 3.4 | 1.54426 / 69.6 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.7978E-04 | -3.0828E-07 | 7.1904E-08 |
| 12 | 0 | -1.8066E-03 | -5.4257E-05 | -7.6508E-06 |
| 15 | 0 | 2.9756E-04 | -6.2953E-06 | -7.7785E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.4 | mm | 0.051 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 8 | mm | 0.04 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 12 | mm | 0.06 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
