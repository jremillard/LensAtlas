# Zoom lens, 6 elements, 39.34 to 110.45 mm, f/4.14 to 11.63

- lens: US6459536B2/example-2
- source: US6459536B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.34 to 110.45
- f_number: 4.14 to 11.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system, and image pickup system
using the same". It has 6 elements and 2 aspheric surfaces. The focal length is 39.34 to 110.45 mm
at f/4.14 to 11.63. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 |
|---|---|---|---|---|---|
| 1 | 39.34 | 4.14 | not given | 16.4 | 7.008078 |
| 2 | 67.88 | 7.12 | not given | 7.77 | 33.961248 |
| 3 | 110.45 | 11.63 | not given | 3.19 | 74.137999 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 250 | 1.3 | 1.7847 / 25.68 | element 1 |
| 2 | 48.65 | 1.5 | air |  |
| 3 | 26.88 | 2.3 | 1.5254 / 55.8 | element 2, asphere |
| 4 | 28.89 | 5.21 | air |  |
| 5 | 194.61 | 3.5 | 1.4875 / 70.23 | element 3 |
| 6 | -12.35 | 1.2 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -28.59 | 2.52 | 1.5254 / 55.8 | element 4, asphere |
| 9 | -20.13 | 2.52 | air |  |
| 10 | -18.16 | 1.38 | 1.4875 / 70.23 | element 5 |
| 11 | -28.62 | 3.8 | air |  |
| 12 | -12.11 | 1.71 | 1.6968 / 55.53 | element 6 |
| 13 | -31.51 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 6.727 | -1.6855E-04 | -1.0574E-06 | -9.4838E-09 | -7.2298E-11 | 0 |
| 8 | 7.4399 | 7.9041E-05 | 4.5234E-07 | -1.7238E-10 | 6.0203E-11 | -3.1965E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.34 | mm | 0.157 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 67.88 | mm | 0.272 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 110.45 | mm | 0.442 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 8, A4. The patent prints 7.9041E-06, and this file uses 7.9041E-05
  (another power of ten). Of all changes of one number it makes the picture sharpest: on the axis
  the blur falls from 116 to 12 micrometers at position 2 and from 480 to 13 at position 3, and it
  falls over the whole field too.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
