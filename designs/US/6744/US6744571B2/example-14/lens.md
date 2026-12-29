# Zoom lens, 9 elements, 6.548 to 19 mm, f/2.02 to 2.8

- lens: US6744571B2/example-14
- source: US6744571B2
- example: Example 14, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.548 to 19
- f_number: 2.02 to 2.8
- half_field_deg: 33.9 to 13.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 6.548 to 19 mm at f/2.02 to 2.8, with a half field of 33.9 to
13.04 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.548 | 2.02 | 33.9 | 1 | 12.59 | 7.1 | 2.01 | 7.249934 |
| 2 | 11.266 | 2.33 | not given | 7.4 | 6.19 | 4.41 | 3.28 | 8.665806 |
| 3 | 19 | 2.8 | 13.04 | 12.09 | 1.5 | 1.35 | 3.97 | 11.044246 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.972 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 19.691 | 0.22 | air |  |
| 3 | 20.405 | 4.96 | 1.7725 / 49.6 | element 2 |
| 4 | 196.549 | d4 | air |  |
| 5 | 42.098 | 1 | 1.7725 / 49.6 | element 3 |
| 6 | 7.09 | 4.71 | air |  |
| 7 | -42.112 | 0.95 | 1.5725 / 57.74 | element 4 |
| 8 | 7.798 | 3.63 | 1.801 / 34.97 | element 5 |
| 9 | 51.433 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 13.438 | 2.85 | 1.58913 / 61.3 | element 6, asphere |
| 12 | -33.468 | 0.2 | air |  |
| 13 | 16.565 | 5 | 1.7725 / 49.6 | element 7 |
| 14 | -9.106 | 0.9 | 1.68893 / 31.07 | element 8 |
| 15 | 7.645 | d15 | air |  |
| 16 | 13.914 | 5 | 1.58913 / 61.3 | element 9, asphere |
| 17 | -26.414 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -1.15802E-04 | -2.30929E-06 | 9.29778E-08 | -1.70572E-09 |
| 16 | 0 | -1.50902E-04 | 7.59738E-06 | -4.34345E-07 | 9.2041E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.548 | mm | 0.0262 | printed | lens table of Example 14 in text.md |
| f_2 | focal length | position 2 | 11.266 | mm | 0.0451 | printed | lens table of Example 14 in text.md |
| f_3 | focal length | position 3 | 19 | mm | 0.076 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
