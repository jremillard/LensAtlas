# Projection lens, 9 elements, 59.412 mm, f/4

- lens: US5390048A/embodiment-3
- source: US5390048A
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 59.412
- f_number: 4
- half_field_deg: 31
- magnification: -0.0651
- wavelength_um: 0.5461
- reading: program

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens
assembly and projection display apparatus". It has 9 elements with spherical surfaces only. The
focal length is 59.412 mm at f/4, with a half field of 31 degrees. It is used at a magnification of
-0.0651.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 859.7557 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.687 | 3 | 1.59143 / 61 | element 1 |
| 2 | 60.665 | 11 | air |  |
| 3 | 154.254 | 13 | 1.62408 / 36.1 | element 2 |
| 4 | -226.9 | 0.2 | air |  |
| 5 | 125.469 | 3 | 1.66152 / 50.6 | element 3 |
| 6 | 41.048 | 42.37 | air |  |
| 7 | 363.713 | 7.5 | 1.62408 / 36.1 | element 4 |
| 8 | -43.43 | 2 | 1.6966 / 53.1 | element 5 |
| 9 | 209.503 | 74.79 | air |  |
| 10 | -216.06 | 2 | 1.79192 / 25.5 | element 6 |
| 11 | 167.098 | 8.5 | 1.51825 / 63.8 | element 7 |
| 12 | -93.405 | 0.3 | air |  |
| 13 | -795.107 | 6.7 | 1.51825 / 63.8 | element 8 |
| 14 | -113.778 | 0.2 | air |  |
| 15 | 186.504 | 8.5 | 1.51825 / 63.8 | element 9 |
| 16 | -135.537 | 170.7167 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 59.412 | mm | 0.238 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 166.842 | mm | 0.667 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification -0.06514657980456026 but no object distance. The object
  distance and the last thickness are calculated from it.
- A plane plate of 1.51825 / 63.8 stands before the image. Its distance is not printed, so it is
  left out.
