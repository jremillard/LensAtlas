# Zoom lens, 10 elements, 4.7 to 18.1 mm, f/2.8 to 4.7

- lens: US7408583B2/example-2
- source: US7408583B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 18.1
- f_number: 2.8 to 4.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Camera, Inc. from the patent "Taking lens apparatus". It has 10
elements and 5 aspheric surfaces. The focal length is 4.7 to 18.1 mm at f/2.8 to 4.7. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 | d18 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7 | 2.8 | not given | 1.308 | 18.544 | 0.5 | 2.396 | 1.190655 |
| 2 | 8.93 | 3.7 | not given | 1.5 | 7.394 | 7.808 | 6.046 | 1.192619 |
| 3 | 18.1 | 4.7 | not given | 1.2 | 0.727 | 3.323 | 17.499 | 1.199365 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.581 | 0.9 | 1.85 / 40.04 | element 1 |
| 2 | 8.967 | 2.365 | air |  |
| 3 | infinity | 9.7 | 1.84666 / 23.82 |  |
| 4 | infinity | d4 | air |  |
| 5 | -89.908 | 1.1 | 1.522 / 52.2 | element 2, asphere |
| 6 | 9.503 | 0.964 | air | asphere |
| 7 | 11.195 | 1.533 | 1.80518 / 25.43 | element 3 |
| 8 | 35.938 | d8 | air |  |
| 9 | 41.873 | 2.051 | 1.67003 / 47.15 | element 4 |
| 10 | -9.073 | 0.892 | 1.84666 / 23.82 | element 5 |
| 11 | -18.353 | d11 | air |  |
| 12 | infinity | 0.722 | air | stop |
| 13 | 7.528 | 2.21 | 1.48749 / 70.44 | element 6 |
| 14 | 92.758 | 0.1 | air |  |
| 15 | 9.446 | 3.641 | 1.75 / 25.14 | element 7 |
| 16 | -5.823 | 0.01 | 1.514 / 42.83 | element 8 |
| 17 | -5.823 | 1.264 | 1.84506 / 23.66 | element 9 |
| 18 | 4.32 | d18 | air | asphere |
| 19 | -19.624 | 2.719 | 1.522 / 52.2 | element 10, asphere |
| 20 | -5.442 | 0.6 | air | asphere |
| 21 | infinity | 1.667 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.556 | air |  |
| 23 | infinity | 0.833 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 4.3287302E-04 | -2.3455601E-05 | 6.1044666E-07 | -7.3047026E-09 |
| 6 | 0 | 3.596687E-04 | -2.4537299E-05 | 6.5258692E-07 | -8.0900599E-09 |
| 18 | 0 | 1.9355856E-04 | 3.7255767E-05 | -7.1943922E-06 | 0 |
| 19 | 0 | 2.0399908E-05 | -1.5841416E-05 | -2.3969077E-06 | 6.2558678E-08 |
| 20 | 0 | 2.0176156E-03 | -6.6245685E-05 | 1.3610484E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 8.93 | mm | 0.0357 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 18.1 | mm | 0.0724 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
