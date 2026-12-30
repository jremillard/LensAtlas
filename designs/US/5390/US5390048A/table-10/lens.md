# Projection lens, 10 elements, 60.345 mm, f/4

- lens: US5390048A/table-10
- source: US5390048A
- example: Table 10, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 60.345
- f_number: 4
- half_field_deg: 30.6
- magnification: -0.0651
- wavelength_um: 0.5461
- reading: program

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens
assembly and projection display apparatus". It has 10 elements and one aspheric surface. The focal
length is 60.345 mm at f/4, with a half field of 30.6 degrees. It is used at a magnification of
-0.0651.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 860.1493 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.6 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.348 | 3 | 1.51825 / 63.8 | element 1 |
| 2 | 50.197 | 15 | air |  |
| 3 | 155.383 | 10 | 1.65222 / 33.6 | element 2 |
| 4 | -216.061 | 0.85 | air |  |
| 5 | 97.077 | 3 | 1.68081 / 55.2 | element 3 |
| 6 | 31.614 | 20 | air |  |
| 7 | -1431.057 | 9.78 | 1.65222 / 33.6 | element 4 |
| 8 | -44.882 | 2 | 1.68081 / 55.2 | element 5 |
| 9 | 397.165 | 79.77 | air |  |
| 10 | -364.035 | 2 | 1.81265 / 25.3 | element 6 |
| 11 | 145.998 | 7.6 | 1.51825 / 63.8 | element 7 |
| 12 | -97.325 | 1.7 | air |  |
| 13 | -426.566 | 5.4 | 1.51825 / 63.8 | element 8 |
| 14 | -92.399 | 0.2 | air |  |
| 15 | 422.296 | 8 | 1.51825 / 63.8 | element 9 |
| 16 | -120.257 | 165 | air |  |
| 17 | infinity | 7 | 1.49383 / 57.2 | element 10 |
| 18 | -89.525 | 8.443928 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | -39.8925 | -9.86547E-07 | 3.07179E-10 | -2.07551E-13 | 1.21892E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60.345 | mm | 0.241 | printed | lens table of Table 10 in text.md |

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
