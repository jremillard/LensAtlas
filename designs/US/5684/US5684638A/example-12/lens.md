# Zoom lens, 5 elements, 38 to 105 mm, f/4.6 to 9.2

- lens: US5684638A/example-12
- source: US5684638A
- example: Example 12, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 105
- f_number: 4.6 to 9.2
- half_field_deg: 29.6 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two-unit zoom lens system having high zoom
ratio". It has 5 elements and 2 aspheric surfaces. The focal length is 38 to 105 mm at f/4.6 to 9.2,
with a half field of 29.6 to 11.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 38 | 4.6 | 29.6 | 15.714 | 8.41653 |
| 2 | 63 | 6.5 | 18.9 | 7.475 | 32.137607 |
| 3 | 105 | 9.2 | 11.6 | 2.466 | 71.989673 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.6727 / 32.1 | element 1 |
| 2 | 69.831 | 1.3 | air | asphere |
| 3 | 164.604 | 9.3 | 1.80518 / 25.43 | element 2 |
| 4 | 52.339 | 6.1 | 1.60311 / 60.7 | element 3 |
| 5 | -14.878 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -55.441 | 3 | 1.58423 / 30.49 | element 4, asphere |
| 8 | -28.457 | 5 | air |  |
| 9 | -11.955 | 1.5 | 1.72916 / 54.68 | element 5 |
| 10 | -60.959 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.8584E-05 | 3.3153E-07 | 9.6265E-09 | -1.4818E-10 | 1.6452E-12 |
| 7 | -1.4605 | 4.1157E-05 | -1.4441E-07 | 1.4753E-08 | -2.1923E-10 | 1.176E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | lens table of Example 12 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.4 | mm | 0.051 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | lens table of Example 12 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.1 | mm | 0.128 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | lens table of Example 12 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72 | mm | 0.288 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
