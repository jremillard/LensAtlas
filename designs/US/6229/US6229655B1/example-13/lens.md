# Zoom lens, 8 elements, 5.4 to 14 mm, f/2.34 to 3.6

- lens: US6229655B1/example-13
- source: US6229655B1
- example: Example 13, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.4 to 14
- f_number: 2.34 to 3.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 4
aspheric surfaces. The focal length is 5.4 to 14 mm at f/2.34 to 3.6. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 5.4 | 2.34 | not given | 16.801 | 1 | 2.012488 |
| 2 | 8.8 | 2.84 | not given | 7.154 | 4.278 | 2.022689 |
| 3 | 14 | 3.6 | not given | 1.5 | 9.371 | 1.975082 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.623 | 0.65 | 1.48749 / 70.44 | element 1 |
| 2 | 9.29 | 1.626 | air |  |
| 3 | 19.577 | 1.4 | 1.5251 / 56.38 | element 2, asphere |
| 4 | 5.973 | 2.273 | air |  |
| 5 | 7.949 | 2.008 | 1.84807 / 28.75 | element 3 |
| 6 | 10.541 | d6 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 5.107 | 2.743 | 1.64626 / 56.17 | element 4 |
| 9 | -9.178 | 0.1 | air |  |
| 10 | -8.533 | 0.6 | 1.5834 / 30.23 | element 5 |
| 11 | 7.962 | 0.849 | air |  |
| 12 | 7.572 | 1.401 | 1.5251 / 56.38 | element 6, asphere |
| 13 | 8.29 | d13 | air |  |
| 14 | 9.062 | 1.423 | 1.5834 / 30.23 | element 7, asphere |
| 15 | 6.924 | 0.747 | air |  |
| 16 | 11.941 | 1.979 | 1.5251 / 56.38 | element 8 |
| 17 | -29.488 | 0.5 | air | asphere |
| 18 | infinity | 3.4 | 1.54426 / 69.6 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.6055E-04 | 4.8397E-08 | 6.7121E-08 |
| 12 | 0 | -2.5048E-03 | -8.7701E-05 | -1.2082E-05 |
| 14 | 0 | -5.2484E-04 | 5.8442E-06 | 8.7159E-09 |
| 17 | 0 | -9.1828E-04 | -5.9033E-06 | 2.7335E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.4 | mm | 0.051 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 8.8 | mm | 0.044 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 14 | mm | 0.07 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
