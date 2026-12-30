# Projection lens, 9 elements, 58.871 mm, f/4

- lens: US5390048A/table-6
- source: US5390048A
- example: Table 6, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 58.871
- f_number: 4
- half_field_deg: 31.2
- magnification: -0.06502
- wavelength_um: 0.5461
- reading: program

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens
assembly and projection display apparatus". It has 9 elements and one aspheric surface. The focal
length is 58.871 mm at f/4, with a half field of 31.2 degrees. It is used at a magnification of
-0.06502.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 859.7812 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.2 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.785 | 3 | 1.59143 / 61 | element 1 |
| 2 | 44.731 | 11 | air | asphere |
| 3 | 208.67 | 8.5 | 1.62408 / 36.1 | element 2 |
| 4 | -247.3 | 0.2 | air |  |
| 5 | 89.943 | 3 | 1.66152 / 50.6 | element 3 |
| 6 | 47.174 | 56.86 | air |  |
| 7 | -626.202 | 2 | 1.6966 / 53.1 | element 4 |
| 8 | 33.179 | 7.5 | 1.62408 / 36.1 | element 5 |
| 9 | -350.264 | 64.79 | air |  |
| 10 | -191.008 | 2 | 1.79192 / 25.5 | element 6 |
| 11 | 143.188 | 7.6 | 1.51825 / 63.8 | element 7 |
| 12 | -104.504 | 0.3 | air |  |
| 13 | -319.534 | 6.7 | 1.51825 / 63.8 | element 8 |
| 14 | -91.674 | 0.2 | air |  |
| 15 | 249.803 | 8.5 | 1.51825 / 63.8 | element 9 |
| 16 | -104.015 | 170.6307 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.377837 | -2.34851E-07 | 4.6747E-12 | 2.11586E-16 | 2.25164E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 58.871 | mm | 0.235 | printed | lens table of Table 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 166.796 | mm | 0.667 | printed | lens table of Table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object: the patent prints the magnification 15.38 from the liquid crystal panel to the screen, but
  no distance. The distance is calculated from it. In all embodiments it is close to 860 mm.
- Stop: the text puts it between the second and the third lens group (surfaces 9 and 10), close to
  surface 9, but does not print the distance.
- A plane plate of 1.51825 / 63.8 stands before the image. Its distance is not printed, so it is
  left out.
