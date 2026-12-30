# Zoom lens, 2 elements, 3.2 to 9.6 mm, f/2.92 to 4

- lens: US6359738B1/example-2
- source: US6359738B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.2 to 9.6
- f_number: 2.92 to 4
- half_field_deg: 33.3 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two-group zoom lens system and display
device having phototaking function". It has 2 elements and 3 aspheric surfaces. The focal length is
3.2 to 9.6 mm at f/2.92 to 4, with a half field of 33.3 to 11.7 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 |
|---|---|---|---|---|---|
| 1 | 3.2 | 2.919 | 33.3 | 21.3509 | 4.855616 |
| 2 | 5.5 | 3.315 | 20.2 | 9.2128 | 5.861337 |
| 3 | 9.6 | 3.995 | 11.7 | 2 | 7.653986 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.2061 | 1 | 1.52542 / 55.78 | element 1, asphere |
| 2 | 6.4043 | d2 | air |  |
| 3 | infinity | 0 | air | stop |
| 4 | 3.0978 | 4.1168 | 1.52542 / 55.78 | element 2, asphere |
| 5 | 22.4068 | d5 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0 | 1.2606E-04 |
| 4 | 0 | -1.3948E-03 |
| 5 | 0 | 9.1819E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.2 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.8555 | mm | 0.0194 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 5.5 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.8612 | mm | 0.0234 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 9.6 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 7.6537 | mm | 0.0306 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
