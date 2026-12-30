# Zoom lens, 9 elements, 9 to 25.6 mm, f/2.8 to 3.52

- lens: US6307685B1/example-13
- source: US6307685B1
- example: Example 13, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 25.6
- f_number: 2.8 to 3.52
- half_field_deg: 33.9 to 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 9 elements and one aspheric
surface. The focal length is 9 to 25.6 mm at f/2.8 to 3.52, with a half field of 33.9 to 12.5
degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 33.9 | 0.4 | 25.67 | 3.5 | 0.731348 |
| 2 | 15.2 | 3.06 | 20.8 | 8.95 | 15.34 | 5.29 | 0.73238 |
| 3 | 25.6 | 3.52 | 12.5 | 15.5 | 6.4 | 7.68 | 0.748814 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.293 | 1 | 1.80518 / 25.4 | element 1 |
| 2 | 18.33 | 5 | 1.7725 / 49.6 | element 2 |
| 3 | 89.419 | d3 | air |  |
| 4 | 32.08 | 0.6 | 1.6968 / 55.5 | element 3 |
| 5 | 8.419 | 4.6 | air |  |
| 6 | -81.778 | 0.6 | 1.60311 / 60.7 | element 4 |
| 7 | 24.24 | 1 | air |  |
| 8 | 13.228 | 1.8 | 1.84666 / 23.8 | element 5 |
| 9 | 21.394 | d9 | air |  |
| 10 | infinity | 0 | air | stop |
| 11 | 13.327 | 2.8 | 1.834 / 37.2 | element 6 |
| 12 | -222.105 | 0.2 | air |  |
| 13 | 12.965 | 3.2 | 1.6935 / 53.2 | element 7, asphere |
| 14 | -19.129 | 0.6 | 1.80518 / 25.4 | element 8 |
| 15 | 8.34 | 2 | air |  |
| 16 | -53.932 | 2.2 | 1.6935 / 53.2 | element 9, asphere |
| 17 | -13.294 | d17 | air |  |
| 18 | infinity | 11.5 | 1.51633 / 64.1 |  |
| 19 | infinity | 0 | air |  |
| 20 | infinity | 2.4 | 1.5488 / 67 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.097649 | -9.5438E-05 | -1.3462E-06 | 9.2496E-10 | -3.7586E-10 |
| 16 | 54.4 | -6.0892E-06 | 3.9212E-06 | -1.1281E-07 | 5.963E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 15.2 | mm | 0.0608 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 25.6 | mm | 0.102 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that an aperture is between the second and the third lens group and may be fixed or
  move with the third group. Its place is not printed. It is put directly in front of the third
  group.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
