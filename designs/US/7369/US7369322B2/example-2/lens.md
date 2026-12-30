# Zoom lens, 12 elements, 5.944 to 16.941 mm, f/3.39 to 5.1

- lens: US7369322B2/example-2
- source: US7369322B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.944 to 16.941
- f_number: 3.39 to 5.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Imaging optical system and image pickup
apparatus". It has 12 elements and 5 aspheric surfaces. The focal length is 5.944 to 16.941 mm at
f/3.39 to 5.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.944 | 3.391 | not given | 5.51 | 0.624 | 5.882 | 3.854 | 1.916 | 0.509668 |
| 2 | 10.046 | 4.189 | not given | 3.162 | 2.973 | 3.534 | 2.145 | 5.973 | 0.512496 |
| 3 | 16.941 | 5.1 | not given | 0.5 | 5.635 | 0.872 | 1.5 | 9.28 | 0.506883 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 229.806 | 0.7 | 1.7725 / 49.36 | element 1 |
| 2 | 6.778 | 2.135 | air | asphere |
| 3 | infinity | 6.5 | 1.84666 / 23.78 |  |
| 4 | infinity | d4 | air |  |
| 5 | 33.843 | 1.418 | 1.497 / 81.61 | element 2 |
| 6 | -16.373 | 0.1 | air |  |
| 7 | 12.132 | 0.6 | 1.84666 / 23.78 | element 3 |
| 8 | 7.156 | 1.735 | 1.883 / 40.8 | element 4 |
| 9 | -2996.718 | d9 | air |  |
| 10 | -22.565 | 0.6 | 1.883 / 40.8 | element 5 |
| 11 | 12.154 | 0.457 | air |  |
| 12 | -61.674 | 1.246 | 1.84666 / 23.78 | element 6 |
| 13 | -5.268 | 0.6 | 1.883 / 40.8 | element 7 |
| 14 | -144.617 | 0.3 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 13.365 | 2.358 | 1.58913 / 61.24 | element 8, asphere |
| 17 | -9.246 | 0.1 | air |  |
| 18 | 21.588 | 2.209 | 1.497 / 81.61 | element 9 |
| 19 | -8.786 | 0.6 | 1.84666 / 23.78 | element 10 |
| 20 | -57.721 | d20 | air |  |
| 21 | 64.262 | 0.866 | 1.6028 / 28.3 | element 11, asphere |
| 22 | 7.989 | d22 | air | asphere |
| 23 | 66.32 | 2.21 | 1.6028 / 28.3 | element 12, asphere |
| 24 | -11.931 | 3.879 | air |  |
| 25 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -3.19946E-04 | -5.88319E-06 | 4.51498E-08 | -4.0197E-09 |
| 16 | 0 | -3.00499E-04 | -4.55811E-06 | 3.9936E-07 | -1.25251E-08 |
| 21 | 0 | 1.24801E-04 | 1.72332E-05 | 1.78258E-07 | 0 |
| 22 | 0 | 4.33081E-04 | 1.12608E-05 | 5.2685E-07 | 0 |
| 23 | 0 | -7.58543E-05 | 1.57758E-06 | -1.20798E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.944 | mm | 0.0238 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 10.046 | mm | 0.0402 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 16.941 | mm | 0.0678 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
