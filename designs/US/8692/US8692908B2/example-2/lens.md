# Zoom lens, 10 elements, 4.05 to 121.47 mm

- lens: US8692908B2/example-2
- source: US8692908B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.05 to 121.47
- f_number: not given
- half_field_deg: 58.1 to 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Image-pickup apparatus and a zoom lens for
the image-pickup apparatus, with distortion correction". It has 10 elements with spherical surfaces
only. The focal length is 4.05 to 121.47 mm, with a half field of 58.1 to 2.1 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d20 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.05 | not given | 58.1 | 1.18 | 32.91 | 11.39 | 7.88 | 0.781696 |
| 2 | 33.88 | not given | 7.6 | 25.8 | 8.29 | 4.95 | 14.32 | 2.974505 |
| 3 | 121.47 | not given | 2.1 | 31.96 | 2.14 | 15.64 | 3.63 | -0.669391 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.29921 | 1.57895 | 1.84666 / 23.9 | element 1 |
| 2 | 32.03515 | 7.75476 | 1.6968 / 55.5 | element 2 |
| 3 | -432.069 | 0.33553 | air |  |
| 4 | 31.55042 | 4.1306 | 1.83481 / 42.7 | element 3 |
| 5 | 79.2039 | d5 | air |  |
| 6 | 42.30873 | 0.98684 | 1.883 / 40.8 | element 4 |
| 7 | 7.9474 | 2.63145 | air |  |
| 8 | -32.9449 | 0.98684 | 1.804 / 46.6 | element 5 |
| 9 | 9.42246 | 1.79096 | air |  |
| 10 | 12.65834 | 2.35823 | 1.92286 / 18.9 | element 6 |
| 11 | 35.86117 | d11 | air |  |
| 12 | infinity | 2.05931 | air | stop |
| 13 | 15.86489 | 4.33576 | 1.58313 / 59.4 | element 7, conic |
| 14 | -44.5237 | 0.70142 | air | conic |
| 15 | 18.04706 | 1.08553 | 1.84666 / 23.9 | element 8 |
| 16 | 12.22853 | d16 | air |  |
| 17 | 26.23259 | 5.35382 | 1.65844 / 50.9 | element 9 |
| 18 | -8.31712 | 0.98684 | 1.84666 / 23.9 | element 10 |
| 19 | -16.9369 | 7.88022 | air |  |
| 20 | infinity | d20 | 1.514 / 60 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 13 | 0.46472 |
| 14 | -57.9269 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.05 | mm | 0.0162 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 33.88 | mm | 0.136 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 121.47 | mm | 0.486 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
