# Zoom lens, 7 elements, 5.15 to 14.935 mm, f/2.83 to 4.85

- lens: US5808810A/example-4
- source: US5808810A
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 14.935
- f_number: 2.83 to 4.85
- half_field_deg: 31.45 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact rear focusing zoom lens system".
It has 7 elements and 2 aspheric surfaces. The focal length is 5.15 to 14.935 mm at f/2.83 to 4.85,
with a half field of 31.45 to 11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d8 | d14 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.83 | 31.45 | 1.5 | 7.507 | 7.489 | 1.2 | 4.227912 |
| 2 | 8.77 | 3.34 | 19.75 | 6.17 | 2.837 | 5.381 | 3.308 | 4.227658 |
| 3 | 14.935 | 4.85 | 11.9 | 7.807 | 1.2 | 1.2 | 7.489 | 4.227604 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.9304 | 3.1 | 1.48749 / 70.21 | element 1 |
| 2 | -59.3182 | d2 | air |  |
| 3 | -80.7394 | 0.8 | 1.834 / 37.17 | element 2 |
| 4 | 4.9178 | 1.8 | air |  |
| 5 | -8.6827 | 0.8 | 1.60311 / 60.7 | element 3 |
| 6 | 6.3033 | 2.8 | 1.834 / 37.17 | element 4 |
| 7 | -16.4736 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 5.5808 | 3.9 | 1.6779 / 55.33 | element 5, asphere |
| 10 | -98.0868 | 0.15 | air |  |
| 11 | 70.8963 | 0.8 | 1.7847 / 26.3 | element 6 |
| 12 | 5.2252 | 0.8 | air |  |
| 13 | 9.565 | 2.3 | 1.58913 / 61.18 | element 7, asphere |
| 14 | -14.9231 | d14 | air |  |
| 15 | infinity | 3.2222 | 1.51633 / 64.15 |  |
| 16 | infinity | 1.7778 | 1.617 / 62.79 |  |
| 17 | infinity | 1.1111 | air |  |
| 18 | infinity | 0.8333 | 1.51633 / 64.15 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | -4.3284E-04 | -3.7824E-06 | -8.5039E-08 | -4.0226E-08 | 1.1806E-09 |
| 13 | 0 | -6.1268E-04 | 1.0595E-04 | -3.8942E-05 | 4.6817E-06 | -2.0025E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 8.77 | mm | 0.0351 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 14.935 | mm | 0.0597 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
