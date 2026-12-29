# Zoom lens, 11 elements, 5.1 to 48.9 mm, f/2.5 to 4.1

- lens: US6101043A/example-10
- source: US6101043A
- example: Example 10, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 48.9
- f_number: 2.5 to 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 11 elements and 6
aspheric surfaces. The focal length is 5.1 to 48.9 mm at f/2.5 to 4.1. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.5 | not given | 0.5 | 12.722 | 6.807 | 1 | 3.402634 |
| 2 | 16 | 3.1 | not given | 13.232 | 5.49 | 3.687 | 4.12 | 3.418202 |
| 3 | 48.9 | 4.1 | not given | 20.307 | 0.5 | 0.2 | 7.607 | 3.449773 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.418 | 0.8 | 1.84823 / 29.42 | element 1 |
| 2 | 23.948 | 3.442 | 1.48749 / 70.44 | element 2 |
| 3 | -157.257 | 0.1 | air |  |
| 4 | 19.745 | 2.46 | 1.4931 / 83.58 | element 3 |
| 5 | 71.793 | d5 | air |  |
| 6 | 25.259 | 0.65 | 1.7725 / 49.77 | element 4 |
| 7 | 6.903 | 3.256 | air |  |
| 8 | -8.565 | 0.7 | 1.7725 / 49.77 | element 5, asphere |
| 9 | 7.817 | 1.712 | 1.84666 / 23.82 | element 6 |
| 10 | -51.478 | d10 | air | asphere |
| 11 | infinity | 0.5 | air | stop |
| 12 | 8.881 | 1.71 | 1.75106 / 51.69 | element 7, asphere |
| 13 | -447.355 | 0.6 | 1.84666 / 23.82 | element 8 |
| 14 | 15.336 | d14 | air | asphere |
| 15 | 6.974 | 2.615 | 1.48749 / 70.44 | element 9 |
| 16 | 74.803 | 0.1 | air |  |
| 17 | 7.833 | 3.107 | 1.48749 / 70.44 | element 10 |
| 18 | -16.439 | 0.125 | air |  |
| 19 | -89.359 | 2.269 | 1.84951 / 38.38 | element 11, asphere |
| 20 | 8.21 | d20 | air | asphere |
| 21 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 7.0923E-04 | -1.6701E-05 | 4.4246E-07 | 0 |
| 10 | 0 | 4.2937E-04 | -6.2961E-06 | -2.2968E-07 | 1.9206E-08 |
| 12 | 0 | -2.2084E-04 | 2.4082E-05 | -3.0206E-06 | 1.4784E-07 |
| 14 | 0 | -6.7988E-05 | 2.3632E-05 | -2.8969E-06 | 1.4902E-07 |
| 19 | 0 | -1.3544E-03 | 1.3398E-05 | -2.1612E-07 | 0 |
| 20 | 0 | -5.8348E-05 | 5.9161E-05 | -4.8072E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 48.9 | mm | 0.196 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
