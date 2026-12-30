# Zoom lens, 11 elements, 4.7 to 18.33 mm, f/2.8 to 4.7

- lens: US7408583B2/example-3
- source: US7408583B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 18.33
- f_number: 2.8 to 4.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Camera, Inc. from the patent "Taking lens apparatus". It has 11
elements and 5 aspheric surfaces. The focal length is 4.7 to 18.33 mm at f/2.8 to 4.7. The table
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

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7 | 2.8 | not given | 6.292 | 13.325 | 0.5 | 1.166 | 1.187847 |
| 2 | 8.93 | 3.7 | not given | 2.96 | 5.877 | 6.977 | 5.469 | 1.185918 |
| 3 | 18.33 | 4.7 | not given | 1.3 | 0.7 | 2.315 | 16.967 | 1.179031 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.875 | 0.954 | 1.85 / 40.04 | element 1 |
| 2 | 9.153 | 2.354 | air |  |
| 3 | infinity | 10.1 | 1.84666 / 23.82 |  |
| 4 | infinity | d4 | air |  |
| 5 | -15.727 | 1.1 | 1.522 / 52.2 | element 2, asphere |
| 6 | 12.473 | 0.918 | air | asphere |
| 7 | 12.002 | 1.5 | 1.80518 / 25.43 | element 3 |
| 8 | 94.922 | d8 | air |  |
| 9 | 84.102 | 1.948 | 1.691 / 54.75 | element 4 |
| 10 | -9.398 | 0.8 | 1.84666 / 23.82 | element 5 |
| 11 | -18.254 | d11 | air |  |
| 12 | infinity | 0.722 | air | stop |
| 13 | 6.914 | 2.634 | 1.67 / 57.07 | element 6 |
| 14 | -178.846 | 0.5 | air |  |
| 15 | -110.237 | 3.6 | 1.713 / 53.93 | element 7 |
| 16 | -6.743 | 0.01 | 1.514 / 42.83 | element 8 |
| 17 | -6.743 | 1 | 1.834 | element 9 |
| 18 | 7.808 | 0.897 | air |  |
| 19 | 10.638 | 1.818 | 1.84506 / 23.66 | element 10, asphere |
| 20 | 8.447 | d20 | air |  |
| 21 | -16.174 | 2.116 | 1.522 / 52.2 | element 11, asphere |
| 22 | -5.13 | 0.6 | air | asphere |
| 23 | infinity | 1.667 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.556 | air |  |
| 25 | infinity | 0.833 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 1.7397967E-03 | -9.1160979E-05 | 2.9224094E-06 | -4.0584567E-08 |
| 6 | 0 | 1.6445071E-03 | -8.8694544E-05 | 2.74702E-06 | -3.6829935E-08 |
| 19 | 0 | -1.0051789E-03 | -4.3416227E-05 | -9.4308727E-07 | 0 |
| 21 | 0 | -1.1122267E-03 | 6.9843781E-05 | -5.6596129E-06 | 1.6600757E-08 |
| 22 | 0 | 1.0462187E-03 | 1.6953135E-05 | -1.3778696E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 8.93 | mm | 0.0357 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 18.33 | mm | 0.0733 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
