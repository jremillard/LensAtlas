# Zoom lens, 8 elements, 5.8 to 29.01 mm

- lens: US7443605B2/example-1
- source: US7443605B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 29.01
- f_number: not given
- half_field_deg: 15.2 to 7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens, imaging device,
and camera having imaging device". It has 8 elements and 4 aspheric surfaces. The focal length is
5.8 to 29.01 mm, with a half field of 15.2 to 7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.8 | not given | not given | 0.8 | 25.375 | 5.336 | 3.75 | 1.107805 |
| 2 | 13 | not given | 15.2 | 7.733 | 9.832 | 9.091 | 5.65 | 1.103796 |
| 3 | 29.01 | not given | 7 | 14.685 | 1.5 | 19.414 | 7.097 | 1.111624 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.937 | 3 | 1.72916 / 54.68 | element 1 |
| 2 | 1056.095 | d2 | air |  |
| 3 | 52.752 | 1 | 1.8061 / 33.27 | element 2 |
| 4 | 8.041 | 4.5 | air |  |
| 5 | -118.668 | 0.8 | 1.665564 / 54.76 | element 3, asphere |
| 6 | 12.368 | 0.658 | air | asphere |
| 7 | 15.125 | 2.3 | 1.846664 / 23.78 | element 4 |
| 8 | 277.268 | d8 | air | stop |
| 9 | infinity | 0.9 | air |  |
| 10 | 7.763 | 1.8 | 1.72916 / 54.68 | element 5 |
| 11 | 313.927 | 1.642 | air |  |
| 12 | 10.871 | 1.9 | 1.665564 / 54.76 | element 6, asphere |
| 13 | -165.351 | 0.7 | 1.846664 / 23.78 | element 7 |
| 14 | 6.158 | d14 | air |  |
| 15 | 14.542 | 2.15 | 1.804313 / 40.87 | element 8, asphere |
| 16 | -685.647 | d16 | air |  |
| 17 | infinity | 2.1 | 1.516798 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -5.38745E-04 | 1.76624E-05 | -3.13459E-07 | 2.17359E-09 |
| 6 | 0 | -6.33175E-04 | 2.01662E-05 | -3.90436E-07 | 2.98778E-09 |
| 12 | 0 | -4.9119E-04 | -1.39572E-05 | 7.33839E-08 | -1.05199E-08 |
| 15 | 0 | -3.48885E-05 | 1.62275E-06 | -6.48592E-08 | 8.94698E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 13 | mm | 0.052 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 29.01 | mm | 0.116 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
