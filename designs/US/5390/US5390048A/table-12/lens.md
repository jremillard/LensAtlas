# Projection lens, 10 elements, 56.408 mm, f/4

- lens: US5390048A/table-12
- source: US5390048A
- example: Table 12, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 56.408
- f_number: 4
- half_field_deg: 32.8
- magnification: -0.06042
- wavelength_um: 0.5461
- reading: program

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens
assembly and projection display apparatus". It has 10 elements and one aspheric surface. The focal
length is 56.408 mm at f/4, with a half field of 32.8 degrees. It is used at a magnification of
-0.06042.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 860.006 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.8 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.383 | 9 | 1.51825 / 63.8 | element 1 |
| 2 | 1845.534 | 0.2 | air |  |
| 3 | 93.695 | 3 | 1.59143 / 61 | element 2 |
| 4 | 47.121 | 14.7 | air |  |
| 5 | 113.826 | 3 | 1.6966 / 53.1 | element 3 |
| 6 | 47.82 | 39.69 | air |  |
| 7 | -54.018 | 2 | 1.6966 / 53.1 | element 4 |
| 8 | 37.545 | 9 | 1.62408 / 36.1 | element 5 |
| 9 | -56.483 | 79.95 | air |  |
| 10 | -132.019 | 2 | 1.79192 / 25.5 | element 6 |
| 11 | 241.207 | 8.5 | 1.51825 / 63.8 | element 7 |
| 12 | -71.42 | 0.3 | air |  |
| 13 | -311.482 | 6.7 | 1.51825 / 63.8 | element 8 |
| 14 | -114.074 | 0.2 | air |  |
| 15 | 176.276 | 8.5 | 1.51825 / 63.8 | element 9 |
| 16 | -137.44 | 165 | air |  |
| 17 | infinity | 8 | 1.49383 / 57.2 | element 10 |
| 18 | -96.369 | 8.462449 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | -40.2603 | -7.81059E-07 | 1.52193E-09 | -7.58747E-13 | 2.44728E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.408 | mm | 0.226 | printed | lens table of Table 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object: the patent prints the magnification 16.55 from the liquid crystal panel to the screen, but
  no distance. The distance is calculated from it. In all embodiments it is close to 860 mm.
- Stop: the text puts it between the second and the third lens group (surfaces 9 and 10), close to
  surface 9, but does not print the distance.
- A plane plate of 1.51825 / 63.8 stands before the image. Its distance is not printed, so it is
  left out.
