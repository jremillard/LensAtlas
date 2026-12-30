# Projection lens, 10 elements, 60.293 mm, f/4.3

- lens: US5390048A/table-11
- source: US5390048A
- example: Table 11, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 60.293
- f_number: 4.3
- half_field_deg: 30.6
- magnification: -0.0651
- wavelength_um: 0.5461
- reading: program

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens
assembly and projection display apparatus". It has 10 elements and one aspheric surface. The focal
length is 60.293 mm at f/4.3, with a half field of 30.6 degrees. It is used at a magnification of
-0.0651.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 860.157 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.6 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.398 | 3 | 1.51825 / 63.8 | element 1 |
| 2 | 52.135 | 15 | air |  |
| 3 | 168.868 | 10 | 1.65222 / 33.6 | element 2 |
| 4 | -204.627 | 0.85 | air |  |
| 5 | 116.583 | 3 | 1.68081 / 55.2 | element 3 |
| 6 | 34.618 | 55 | air |  |
| 7 | -1192.442 | 4 | 1.65222 / 33.6 | element 4 |
| 8 | -36.333 | 2 | 1.68081 / 55.2 | element 5 |
| 9 | 500.097 | 52.09 | air |  |
| 10 | -214.689 | 2 | 1.81265 / 25.3 | element 6 |
| 11 | 133.307 | 7.6 | 1.51825 / 63.8 | element 7 |
| 12 | -105.752 | 1.7 | air |  |
| 13 | -1927.078 | 5.4 | 1.51825 / 63.8 | element 8 |
| 14 | -92.932 | 0.2 | air |  |
| 15 | 277.825 | 8 | 1.51825 / 63.8 | element 9 |
| 16 | -105.824 | 165 | air |  |
| 17 | infinity | 7 | 1.49383 / 57.2 | element 10 |
| 18 | -108.49 | 8.443204 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | -66.6516 | -8.2194E-07 | 2.79799E-10 | -1.94168E-13 | 1.16597E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60.293 | mm | 0.241 | printed | lens table of Table 11 in text.md |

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
