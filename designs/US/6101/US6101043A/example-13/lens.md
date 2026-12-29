# Camera lens, 11 elements, 5.1 to 48.8 mm, f/2.88 to 4.1

- lens: US6101043A/example-13
- source: US6101043A
- example: Example 13, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 48.8
- f_number: 2.88 to 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 11 elements and 6
aspheric surfaces. The focal length is 5.1 to 48.8 mm at f/2.88 to 4.1. The table gives 3 positions.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.88 | not given | 0.5 | 12.44 | 5.822 | 1 | 5.931529 |
| 2 | 16 | 3.74 | not given | 13.388 | 4.98 | 1.575 | 5.247 | 5.942315 |
| 3 | 48.8 | 4.1 | not given | 23.79 | 0.5 | 0.2 | 6.622 | 5.963455 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.089 | 0.8 | 1.84947 / 36.15 | element 1 |
| 2 | 22.689 | 3.368 | 1.48749 / 70.44 | element 2 |
| 3 | -268.849 | 0.1 | air |  |
| 4 | 20.608 | 2.606 | 1.4931 / 83.58 | element 3 |
| 5 | 103.926 | d5 | air |  |
| 6 | 18.124 | 0.65 | 1.7725 / 49.77 | element 4 |
| 7 | 6.084 | 4.87 | air |  |
| 8 | -6.916 | 0.7 | 1.7725 / 49.77 | element 5, asphere |
| 9 | 13.205 | 1.411 | 1.84666 / 23.82 | element 6 |
| 10 | -21.602 | d10 | air | asphere |
| 11 | infinity | 0.5 | air | stop |
| 12 | 15.792 | 1.575 | 1.7545 / 51.57 | element 7, asphere |
| 13 | -23.111 | 0.6 | 1.84666 / 23.82 | element 8 |
| 14 | 213.351 | d14 | air | asphere |
| 15 | 5.73 | 2.725 | 1.48749 / 70.44 | element 9 |
| 16 | 141.739 | 0.1 | air |  |
| 17 | 14.74 | 1.783 | 1.48749 / 70.44 | element 10 |
| 18 | -16.22 | 0.1 | air |  |
| 19 | 318.459 | 1 | 1.84889 / 32.66 | element 11, asphere |
| 20 | 8.319 | d20 | air | asphere |
| 21 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 9.136E-04 | -3.8654E-05 | 1.3085E-06 | 0 |
| 10 | 0 | 4.0438E-04 | -1.617E-05 | -2.0488E-07 | 3.6662E-08 |
| 12 | 0 | -1.4855E-04 | 2.7632E-05 | -3.8928E-06 | 1.9997E-07 |
| 14 | 0 | -5.3448E-05 | 1.548E-05 | -1.8236E-06 | 8.0884E-08 |
| 19 | 0 | -1.1631E-03 | 3.2367E-06 | -1.0732E-06 | 0 |
| 20 | 0 | 2.6988E-04 | 3.7732E-05 | 1.356E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 48.8 | mm | 0.195 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 10, 14, 20 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
