# Zoom lens, 10 elements, 6.46 to 19 mm, f/2.03 to 2.86

- lens: US6331917B1/example-16
- source: US6331917B1
- example: Example 16, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.46 to 19
- f_number: 2.03 to 2.86
- half_field_deg: 34.26 to 13.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements and
2 aspheric surfaces. The focal length is 6.46 to 19 mm at f/2.03 to 2.86, with a half field of 34.26
to 13.04 degrees. The table gives 3 positions.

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
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.46 | 2.03 | 34.26 | 1 | 12.25 | 7.87 | 2.96 | 7.211895 |
| 2 | 11.267 | 2.36 | not given | 7.29 | 5.96 | 4.72 | 4.38 | 8.932637 |
| 3 | 19 | 2.86 | 13.04 | 11.76 | 1.5 | 1.35 | 4.8 | 11.890359 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.399 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 30.45 | 3.42 | 1.7725 / 49.6 | element 2 |
| 3 | 73.068 | 0.2 | air |  |
| 4 | 30.537 | 4 | 1.60311 / 60.64 | element 3 |
| 5 | 114.998 | d5 | air |  |
| 6 | 37.983 | 1 | 1.8061 / 40.92 | element 4 |
| 7 | 7.134 | 4.94 | air |  |
| 8 | -34.697 | 0.95 | 1.59551 / 39.24 | element 5 |
| 9 | 7.91 | 3.74 | 1.80518 / 25.42 | element 6 |
| 10 | 61.919 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 20.148 | 3.82 | 1.58913 / 61.3 | element 7, asphere |
| 13 | -27.415 | 0.2 | air |  |
| 14 | 11.775 | 5 | 1.7725 / 49.6 | element 8 |
| 15 | -16.598 | 0.9 | 1.74077 / 27.79 | element 9 |
| 16 | 7.678 | d16 | air |  |
| 17 | 14.447 | 5 | 1.58913 / 61.3 | element 10, asphere |
| 18 | -24.089 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -4.84618E-05 | -1.50477E-06 | 6.27337E-08 | -9.73311E-10 |
| 17 | 0 | -1.24232E-04 | 4.55032E-06 | -2.09257E-07 | 3.76691E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.46 | mm | 0.0258 | printed | lens table of Example 16 in text.md |
| f_2 | focal length | position 2 | 11.267 | mm | 0.0451 | printed | lens table of Example 16 in text.md |
| f_3 | focal length | position 3 | 19 | mm | 0.076 | printed | lens table of Example 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
