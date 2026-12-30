# Projection lens, 10 elements, 60.509 mm, f/4

- lens: US5390048A/table-9
- source: US5390048A
- example: Table 9, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 60.509
- f_number: 4
- half_field_deg: 30.5
- magnification: -0.0651
- wavelength_um: 0.5461
- reading: program

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens
assembly and projection display apparatus". It has 10 elements and one aspheric surface. The focal
length is 60.509 mm at f/4, with a half field of 30.5 degrees. It is used at a magnification of
-0.0651.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 860.1275 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.5 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.754 | 3 | 1.59143 / 61 | element 1 |
| 2 | 60.466 | 10 | air |  |
| 3 | 114.559 | 10.5 | 1.62408 / 36.1 | element 2 |
| 4 | -269.553 | 0.2 | air |  |
| 5 | 111.591 | 3 | 1.66152 / 50.6 | element 3 |
| 6 | 35.325 | 28.54 | air |  |
| 7 | 4306.29 | 13.4 | 1.62408 / 36.1 | element 4 |
| 8 | -27.17 | 12.45 | 1.6966 / 53.1 | element 5 |
| 9 | 173.195 | 62.87 | air |  |
| 10 | -194.62 | 2 | 1.79192 / 25.5 | element 6 |
| 11 | 183.071 | 8.5 | 1.51825 / 63.8 | element 7 |
| 12 | -83.796 | 0.3 | air |  |
| 13 | -509.902 | 6.7 | 1.51825 / 63.8 | element 8 |
| 14 | -97.465 | 0.2 | air |  |
| 15 | 252.748 | 8.5 | 1.51825 / 63.8 | element 9 |
| 16 | -113.928 | 169.15 | air |  |
| 17 | infinity | 8 | 1.49383 / 57.2 | element 10 |
| 18 | -87.188 | 8.445849 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | -40.5946 | -4.74285E-07 | 1.89496E-10 | 2.09117E-13 | 1.00847E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60.509 | mm | 0.242 | printed | lens table of Table 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object: the patent prints the magnification 15.36 from the liquid crystal panel to the screen, but
  no distance. The distance is calculated from it. In all embodiments it is close to 860 mm.
- Stop: the text puts it between the second and the third lens group (surfaces 9 and 10), close to
  surface 9, but does not print the distance.
- A plane plate of 1.51825 / 63.8 stands before the image. Its distance is not printed, so it is
  left out.
