# Zoom lens, 9 elements, 6.562 to 19 mm, f/2.03 to 2.98

- lens: US6185048B1/example-15
- source: US6185048B1
- example: Example 15, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.562 to 19
- f_number: 2.03 to 2.98
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 6.562 to 19 mm at f/2.03 to 2.98. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.562 | 2.03 | not given | 1 | 12.07 | 7.83 | 1.29 | 5.963088 |
| 2 | 11.266 | 2.41 | not given | 7.09 | 5.98 | 4.88 | 3.19 | 6.998788 |
| 3 | 19 | 2.98 | not given | 11.56 | 1.5 | 1.35 | 4.54 | 9.198519 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.565 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 22.25 | 5.28 | 1.6968 / 55.53 | element 2 |
| 3 | 146.29 | d3 | air |  |
| 4 | 33.155 | 1.2 | 1.84666 / 23.78 | element 3 |
| 5 | 7.643 | 5.94 | air |  |
| 6 | -32.864 | 0.95 | 1.58913 / 61.14 | element 4 |
| 7 | 9.442 | 5 | 1.84666 / 23.78 | element 5 |
| 8 | 72.713 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 13.995 | 4.65 | 1.58913 / 61.3 | element 6, asphere |
| 11 | -26.315 | 0.2 | air |  |
| 12 | 11.896 | 5 | 1.7725 / 49.6 | element 7 |
| 13 | -19.763 | 0.9 | 1.80518 / 25.42 | element 8 |
| 14 | 7.049 | d14 | air |  |
| 15 | 12.657 | 5 | 1.58913 / 61.3 | element 9, asphere |
| 16 | -36.523 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -8.42531E-05 | -1.06102E-06 | 4.82414E-08 | -7.21004E-10 |
| 15 | 0 | -1.53723E-04 | 8.03934E-06 | -4.64104E-07 | 9.96594E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.562 | mm | 0.0262 | printed | lens table of Example 15 in text.md |
| f_2 | focal length | position 2 | 11.266 | mm | 0.0451 | printed | lens table of Example 15 in text.md |
| f_3 | focal length | position 3 | 19 | mm | 0.076 | printed | lens table of Example 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
