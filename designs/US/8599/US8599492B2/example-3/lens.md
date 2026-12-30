# Zoom lens, 12 elements, 4.7 to 44.7 mm, f/3.51 to 5.86

- lens: US8599492B2/example-3
- source: US8599492B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 44.7
- f_number: 3.51 to 5.86
- half_field_deg: 40.5 to 5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens". It has 12 elements and 5
aspheric surfaces. The focal length is 4.7 to 44.7 mm at f/3.51 to 5.86, with a half field of 40.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7 | 3.51 | 40.5 | 0.6 | 15.09 | 1.19 | 4.69 | 1.01649 |
| 2 | 14.5 | 4.54 | 15.5 | 7.67 | 3.96 | 1.76 | 8.68 | 1.02665 |
| 3 | 44.7 | 5.86 | 5 | 16.36 | 2.18 | 14.66 | 3 | 1.015042 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.706 | 0.7 | 1.846663 / 23.7 | element 1 |
| 2 | 13.402 | 0.01 | 1.514 / 42.8 | element 2 |
| 3 | 13.402 | 4.71 | 1.496997 / 81.6 | element 3 |
| 4 | -117.677 | d4 | air | asphere |
| 5 | -135.042 | 0.7 | 1.903658 / 31.3 | element 4 |
| 6 | 6.583 | 3 | air |  |
| 7 | -25.439 | 0.55 | 1.620409 / 60.3 | element 5 |
| 8 | 7.712 | 0.01 | 1.514 / 42.8 | element 6 |
| 9 | 7.712 | 1.91 | 1.92286 / 20.8 | element 7 |
| 10 | 50.556 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 4.012 | 3.43 | 1.56384 / 60.8 | element 8 |
| 13 | -25.477 | 0.01 | 1.514 / 42.8 | element 9 |
| 14 | -25.477 | 0.8 | 1.846663 / 23.7 | element 10 |
| 15 | 8.969 | 0.53 | air |  |
| 16 | 7.087 | 1 | 1.903658 / 31.3 | element 11, asphere |
| 17 | 7.008 | d17 | air | asphere |
| 18 | 12.384 | 2.14 | 1.72916 / 54.6 | element 12, asphere |
| 19 | -62.324 | d19 | air | asphere |
| 20 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 2.217E-05 | -1.244E-08 | -4.2E-10 | 5.513E-12 | -2.452E-14 |
| 16 | 0 | -6.004E-03 | -5.872E-04 | 1.29E-05 | -9.19E-06 | 0 |
| 17 | 0 | -4.024E-03 | -4.162E-04 | 2.001E-05 | 0 | 0 |
| 18 | 0 | -1.659E-04 | -1.428E-05 | -9.612E-08 | 0 | 0 |
| 19 | 0 | -1.332E-04 | -3.142E-05 | 6.768E-07 | -8.926E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.001 | mm | 0.02 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 14.5 | mm | 0.058 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.001 | mm | 0.033 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 44.7 | mm | 0.179 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.001 | mm | 0.0224 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
