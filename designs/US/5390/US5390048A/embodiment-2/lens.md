# Projection lens, 9 elements, 59.184 mm, f/4

- lens: US5390048A/embodiment-2
- source: US5390048A
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 59.184
- f_number: 4
- half_field_deg: 30.5
- magnification: -0.0651
- wavelength_um: 0.5461
- reading: program

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens
assembly and projection display apparatus". It has 9 elements with spherical surfaces only. The
focal length is 59.184 mm at f/4, with a half field of 30.5 degrees. It is used at a magnification
of -0.0651.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 860.262 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.5 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.895 | 3 | 1.59143 / 61 | element 1 |
| 2 | 53.046 | 10 | air |  |
| 3 | 210.76 | 10 | 1.62408 / 36.1 | element 2 |
| 4 | -206.408 | 0.2 | air |  |
| 5 | 103.776 | 3 | 1.66152 / 50.6 | element 3 |
| 6 | 40.64 | 36.72 | air |  |
| 7 | -220.334 | 2 | 1.6966 / 53.1 | element 4 |
| 8 | 30.282 | 9.3 | 1.62408 / 36.1 | element 5 |
| 9 | -536.612 | 69.98 | air |  |
| 10 | -267.106 | 2 | 1.79192 / 25.5 | element 6 |
| 11 | 127.437 | 7.6 | 1.51825 / 63.8 | element 7 |
| 12 | -118.744 | 3.07 | air |  |
| 13 | -417.756 | 6.7 | 1.51825 / 63.8 | element 8 |
| 14 | -86.225 | 0.2 | air |  |
| 15 | 215.46 | 7.5 | 1.51825 / 63.8 | element 9 |
| 16 | -115.272 | 170.7461 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 59.184 | mm | 0.237 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 166.883 | mm | 0.668 | printed | lens table of Embodiment 2 in text.md |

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
