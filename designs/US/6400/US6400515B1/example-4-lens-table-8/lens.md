# Zoom lens, 13 elements, 6 to 34.6 mm, f/2.73 to 3.4

- lens: US6400515B1/example-4-lens-table-8
- source: US6400515B1
- example: Example 4 lens table 8, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 34.6
- f_number: 2.73 to 3.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking optical system, image taking apparatus, and
method for converting frame-format in a taking optical system". It has 13 elements and 5 aspheric
surfaces. The focal length is 6 to 34.6 mm at f/2.73 to 3.4. The table gives 3 positions.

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
| 1 | 6 | 2.73 | not given | 0.5 | 15.126 | 4.717 | 0.4 | 2.292407 |
| 2 | 14.1 | 3 | not given | 8.903 | 6.723 | 2.4 | 2.717 | 2.297281 |
| 3 | 34.6 | 3.4 | not given | 15.126 | 0.5 | 0.2 | 4.917 | 2.285727 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.292 | 0.8 | 1.8335 / 21 | element 1 |
| 2 | 28.707 | 3.874 | 1.49411 / 69.48 | element 2 |
| 3 | -88.318 | 0.1 | air |  |
| 4 | 19.533 | 2.187 | 1.74575 / 51.87 | element 3 |
| 5 | 38.766 | d5 | air |  |
| 6 | 76.536 | 0.75 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 7.248 | 4.289 | air | asphere |
| 8 | -9.577 | 0.7 | 1.48749 / 70.44 | element 5 |
| 9 | 14.103 | 1.327 | 1.8335 / 21 | element 6 |
| 10 | 119.341 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 14.886 | 1.645 | 1.76163 / 50.36 | element 7 |
| 13 | -54.79 | 1 | 1.84666 / 23.82 | element 8 |
| 14 | 47.323 | d14 | air | asphere |
| 15 | 7.049 | 3.069 | 1.6503 / 49.41 | element 9 |
| 16 | -87.401 | 1.297 | air |  |
| 17 | 107.653 | 1 | 1.84666 / 23.82 | element 10, asphere |
| 18 | 7.817 | 1.736 | air | asphere |
| 19 | 10.41 | 2.338 | 1.48749 / 70.44 | element 11 |
| 20 | -16.932 | d20 | air |  |
| 21 | 117.244 | 0.8 | 1.7545 / 51.57 | element 12 |
| 22 | 6.4 | 0.1 | air |  |
| 23 | 6.592 | 2.286 | 1.64387 / 44.47 | element 13 |
| 24 | 45.168 | 1 | air |  |
| 25 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.5037E-04 | -4.1303E-07 | -6.7332E-09 | 0 |
| 7 | 0 | 1.1096E-04 | 2.5794E-06 | 1.6455E-07 | 0 |
| 14 | 0 | 3.0579E-05 | 3.4943E-06 | -4.1149E-07 | 1.6505E-08 |
| 17 | 0 | -4.6605E-04 | 4.2583E-07 | -1.7528E-09 | 0 |
| 18 | 0 | 3.9333E-04 | 1.2845E-05 | 6.5431E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | lens table of Example 4 lens table 8 in text.md |
| f_2 | focal length | position 2 | 14.1 | mm | 0.0564 | printed | lens table of Example 4 lens table 8 in text.md |
| f_3 | focal length | position 3 | 34.6 | mm | 0.138 | printed | lens table of Example 4 lens table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
