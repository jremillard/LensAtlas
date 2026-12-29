# Zoom lens, 11 elements, 5.1 to 29.4 mm, f/2.28 to 2.88

- lens: US6400515B1/example-2
- source: US6400515B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 29.4
- f_number: 2.28 to 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking optical system, image taking apparatus, and
method for converting frame-format in a taking optical system". It has 11 elements and 5 aspheric
surfaces. The focal length is 5.1 to 29.4 mm at f/2.28 to 2.88. The table gives 3 positions.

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
| 1 | 5.1 | 2.28 | not given | 0.5 | 15.092 | 4.771 | 1.336 | 3.509508 |
| 2 | 12 | 2.51 | not given | 8.898 | 6.694 | 2.465 | 3.642 | 3.512958 |
| 3 | 29.4 | 2.88 | not given | 15.092 | 0.5 | 0.2 | 5.907 | 3.503291 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.384 | 0.8 | 1.8335 / 21 | element 1 |
| 2 | 26.902 | 3.548 | 1.48749 / 70.44 | element 2 |
| 3 | -87.224 | 0.1 | air |  |
| 4 | 18.69 | 1.903 | 1.71785 | element 3 |
| 5 | 34.111 | d5 | air |  |
| 6 | 53.697 | 0.75 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 7.151 | 4.412 | air | asphere |
| 8 | -9.136 | 0.7 | 1.48749 | element 5 |
| 9 | 14.748 | 1.249 | 1.8335 / 21 | element 6 |
| 10 | 166.857 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 16.402 | 1.569 | 1.7545 | element 7 |
| 13 | -73.572 | 1 | 1.84666 / 23.82 | element 8 |
| 14 | 47.167 | d14 | air | asphere |
| 15 | 6.93 | 3.195 | 1.64598 | element 9 |
| 16 | -49.092 | 1.247 | air |  |
| 17 | -259.88 | 1 | 1.84666 / 23.82 | element 10, asphere |
| 18 | 8.606 | 2.029 | air | asphere |
| 19 | 10.973 | 2.385 | 1.48757 | element 11 |
| 20 | -15.859 | d20 | air |  |
| 21 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 5.0768E-05 | 2.704E-06 | -3.2896E-08 | 0 |
| 7 | 0 | -2.6886E-06 | 2.4656E-06 | 2.8044E-07 | 0 |
| 14 | 0 | 2.9944E-05 | 2.3942E-06 | -2.651E-07 | 1.0143E-08 |
| 17 | 0 | -4.3785E-04 | -8.5525E-07 | -5.52E-08 | 0 |
| 18 | 0 | 4.921E-04 | 1.273E-05 | 6.6578E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 29.4 | mm | 0.118 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
