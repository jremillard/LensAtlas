# Zoom lens, 5 elements, 25 to 60 mm, f/4.65 to 8.07

- lens: US5793532A/example-8
- source: US5793532A
- example: Example 8, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25 to 60
- f_number: 4.65 to 8.07
- half_field_deg: 33.95 to 15.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 5 elements and 4
aspheric surfaces. The focal length is 25 to 60 mm at f/4.65 to 8.07, with a half field of 33.95 to
15.95 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d9 | d11 |
|---|---|---|---|---|---|---|---|
| 1 | 25 | 4.65 | 33.95 | 10.8276 | 0.6 | 15.0322 | 6.495517 |
| 2 | 38.7 | 6 | 24.35 | 9.1237 | 1.5754 | 10.1355 | 21.534332 |
| 3 | 60 | 8.07 | 15.95 | 2.9859 | 2.2563 | 9.2331 | 35.536961 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -101.2723 | 1.32 | 1.72916 / 54.68 | element 1 |
| 2 | 36.9731 | d2 | air | asphere |
| 3 | 13.0008 | 4.3 | 1.60342 / 38.01 | element 2 |
| 4 | -109.1495 | 0.252 | air |  |
| 5 | -46.8098 | 1.25 | 1.80518 / 25.43 | element 3, asphere |
| 6 | 16.8896 | d6 | air |  |
| 7 | 14.1562 | 3.5 | 1.53172 / 48.91 | element 4 |
| 8 | -13.0706 | 0.8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -9.3827 | 1.8 | 1.72916 / 54.68 | element 5, asphere |
| 11 | -29.8564 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.8876E-05 | -1.7838E-08 | 1.2882E-09 | -1.9803E-12 |
| 5 | 0 | -1.4851E-04 | 6.7327E-07 | -5.0872E-08 | 1.1489E-09 |
| 8 | 0 | -8.4242E-06 | 8.8403E-07 | 1.0016E-08 | -2.7367E-11 |
| 10 | 0 | -1.843E-05 | -3.0893E-06 | 8.2265E-08 | -8.6231E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25 | mm | 0.1 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 38.7 | mm | 0.155 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
