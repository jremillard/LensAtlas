# Zoom lens, 7 elements, 3.7 to 11.1 mm, f/2.8 to 4.52

- lens: US6900947B2/example-8
- source: US6900947B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.7 to 11.1
- f_number: 2.8 to 4.52
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Imaging lens device". It has 7 elements and 2
aspheric surfaces. The focal length is 3.7 to 11.1 mm at f/2.8 to 4.52. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 3.7 | 2.8 | not given | 14.094 | 3.532 | 0.6 | 0.719892 |
| 2 | 6.4 | 3.26 | not given | 4.624 | 4.546 | 1.854 | 0.717023 |
| 3 | 11.1 | 4.52 | not given | 0.758 | 9.953 | 1.737 | 0.667055 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.437 | 0.6 | 1.77377 / 47.17 | element 1 |
| 2 | 4.065 | 2.427 | air | asphere |
| 3 | 6.638 | 1.7 | 1.84666 / 23.78 | element 2 |
| 4 | 9.175 | d4 | air |  |
| 5 | infinity | 0.641 | air | stop |
| 6 | 5.996 | 1.6 | 1.58913 / 61.25 | element 3, asphere |
| 7 | -7.178 | 0.1 | air |  |
| 8 | 15.198 | 1.405 | 1.6516 / 58.4 | element 4 |
| 9 | -3.484 | 0.801 | 1.8042 / 46.5 | element 5 |
| 10 | -3.02 | 0.6 | 1.59551 / 39.22 | element 6 |
| 11 | 3.194 | d11 | air |  |
| 12 | 9.016 | 1.5 | 1.48749 / 70.44 | element 7, asphere |
| 13 | -16.883 | d13 | air |  |
| 14 | infinity | 1.7 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.952656 | 8.7594E-04 | 4.2505E-05 | -1.9104E-06 | 1.0896E-07 | 0 |
| 6 | 0.2926 | -2.6982E-03 | -1.1629E-04 | -8.91545E-06 | 9.4521E-06 | -1.7799E-06 |
| 12 | -5.5109 | 2.2605E-04 | 1.3383E-04 | -2.5198E-05 | 2.4106E-06 | -9.1614E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.7 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 6.4 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 11.1 | mm | 0.051 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
