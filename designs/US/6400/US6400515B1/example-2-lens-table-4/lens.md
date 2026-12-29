# Zoom lens, 13 elements, 6.6 to 38.1 mm, f/2.9 to 3.72

- lens: US6400515B1/example-2-lens-table-4
- source: US6400515B1
- example: Example 2 lens table 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.6 to 38.1
- f_number: 2.9 to 3.72
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking optical system, image taking apparatus, and
method for converting frame-format in a taking optical system". It has 13 elements and 5 aspheric
surfaces. The focal length is 6.6 to 38.1 mm at f/2.9 to 3.72. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.6 | 2.9 | not given | 0.5 | 15.092 | 4.771 | 0.1 | 3.959279 |
| 2 | 15.5 | 3.22 | not given | 8.898 | 6.694 | 2.465 | 2.405 | 3.966736 |
| 3 | 38.1 | 3.72 | not given | 15.092 | 0.5 | 0.2 | 4.671 | 3.948867 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.384 | 0.8 | 1.8335 / 21 | element 1 |
| 2 | 26.902 | 3.548 | 1.48749 | element 2 |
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
| 21 | 49.436 | 0.6 | 1.7545 | element 12 |
| 22 | 5.976 | 0.102 | air |  |
| 23 | 6.145 | 1.807 | 1.57277 | element 13 |
| 24 | 28.181 | 1 | air |  |
| 25 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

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
| f_1 | focal length | position 1 | 6.6 | mm | 0.051 | printed | lens table of Example 2 lens table 4 in text.md |
| f_2 | focal length | position 2 | 15.5 | mm | 0.062 | printed | lens table of Example 2 lens table 4 in text.md |
| f_3 | focal length | position 3 | 38.1 | mm | 0.152 | printed | lens table of Example 2 lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
