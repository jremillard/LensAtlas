# Projection lens, 9 elements, 59.197 mm, f/4

- lens: US5390048A/embodiment-1
- source: US5390048A
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 59.197
- f_number: 4
- half_field_deg: 30.5
- magnification: -0.0651
- wavelength_um: 0.5461
- reading: program

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens
assembly and projection display apparatus". It has 9 elements with spherical surfaces only. The
focal length is 59.197 mm at f/4, with a half field of 30.5 degrees. It is used at a magnification
of -0.0651.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 859.8495 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.5 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.033 | 3 | 1.59143 / 61 | element 1 |
| 2 | 55.32 | 11 | air |  |
| 3 | 234.256 | 8.5 | 1.62408 / 36.1 | element 2 |
| 4 | -215.585 | 0.2 | air |  |
| 5 | 114.654 | 3 | 1.66152 / 50.6 | element 3 |
| 6 | 42.615 | 46.18 | air |  |
| 7 | -281.756 | 2 | 1.6966 / 53.1 | element 4 |
| 8 | 28.047 | 7.5 | 1.62408 / 36.1 | element 5 |
| 9 | -681.778 | 64.17 | air |  |
| 10 | -211.007 | 2 | 1.79192 / 25.5 | element 6 |
| 11 | 135.251 | 7.6 | 1.51825 / 63.8 | element 7 |
| 12 | -105.699 | 0.3 | air |  |
| 13 | -381.373 | 6.7 | 1.51825 / 63.8 | element 8 |
| 14 | -88.427 | 0.2 | air |  |
| 15 | 238.375 | 8.5 | 1.51825 / 63.8 | element 9 |
| 16 | -99.555 | 170.7131 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 59.197 | mm | 0.237 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 166.854 | mm | 0.667 | printed | lens table of Embodiment 1 in text.md |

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
