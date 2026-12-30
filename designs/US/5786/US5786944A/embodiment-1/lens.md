# Zoom lens, 6 elements, 102 to 195 mm, f/4.6 to 5.8

- lens: US5786944A/embodiment-1
- source: US5786944A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102 to 195
- f_number: 4.6 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 4
aspheric surfaces. The focal length is 102 to 195 mm at f/4.6 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 102 | 4.6 | not given | 14.039 | 1 | 22.688 | 35.469287 |
| 2 | 140 | 5.8 | not given | 24.553 | 1 | 12.138 | 63.975848 |
| 3 | 195 | 5.8 | not given | 33.196 | 1 | 3.2 | 104.571962 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -169.365 | 2 | 1.74 / 28.26 | element 1 |
| 2 | -1306.472 | 0.971 | air |  |
| 3 | 45.676 | 5 | 1.48749 / 70.44 | element 2 |
| 4 | -1437.442 | d4 | air |  |
| 5 | 28.504 | 5 | 1.71736 / 29.42 | element 3, asphere |
| 6 | 21.194 | 4.934 | air | asphere |
| 7 | -113.038 | 9.798 | 1.48749 / 70.44 | element 4 |
| 8 | -22.848 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -32.993 | 3 | 1.7552 / 27.51 | element 5, asphere |
| 11 | -24.878 | 2.5 | air | asphere |
| 12 | -23.411 | 1 | 1.72 / 50.31 | element 6 |
| 13 | -131.625 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 0 | -2.6445E-05 | 0 | -1.0097E-07 | 0 | 3.524E-10 | 0 | -4.1137E-12 | 0 | 1.2761E-14 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | -2.7677E-05 | 0 | -1.2567E-07 | 0 | 2.8046E-10 | 0 | -4.8853E-12 | 0 | 2.2406E-14 | 0 | 8.0357E-20 | 0 | 1.7989E-21 |
| 10 | 0 | -8.1495E-05 | 2.7205E-05 | -2.8129E-06 | 1.3213E-07 | -6.2289E-11 | -6.2048E-10 | -1.6606E-12 | -1.5232E-12 | 7.7273E-15 | 9.8806E-15 | 1.4722E-19 | 7.8203E-20 | 6.1697E-21 | 3.5458E-22 |
| 11 | 0 | -7.32E-05 | 1.67E-05 | -9.9E-07 | -1.53E-08 | 4.81E-10 | -2.33E-10 | -1.73E-11 | 7.43E-13 | 2.99E-14 | -5.86E-17 | -3.83E-19 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102 | mm | 0.408 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 140 | mm | 0.56 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
