# Zoom projection lens, 18 elements, 10 to 16.4 mm, f/2.49

- lens: US8693105B2/example-7
- source: US8693105B2
- example: Example 7, in text.md
- type: zoom projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 16.4
- f_number: 2.49
- half_field_deg: 27.6 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Fujifilm Corporation from the patent "Variable magnification optical
system for projection and projection-type display apparatus". It has 18 elements with spherical
surfaces only. The focal length is 10 to 16.4 mm at f/2.49, with a half field of 27.6 to 17.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d15 | d21 | d39 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.49 | 27.6 | 27.9979 | 5.0631 | 1.0333 | 0.001591 |
| 2 | 12.81 | 2.49 | not given | 20.213 | 1.0422 | 12.8391 | 0.003617 |
| 3 | 16.4 | 2.49 | 17.5 | 8.1069 | 0.6278 | 25.3596 | 0.003474 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.6206 | 3.7713 | 1.5168 / 64.2 | element 1 |
| 2 | infinity | 0.1295 | air |  |
| 3 | 29.7794 | 1.0359 | 1.713 / 53.94 | element 2 |
| 4 | 15.5304 | 5.1631 | air |  |
| 5 | -68.8546 | 0.9323 | 1.618 / 63.33 | element 3 |
| 6 | 17.6567 | 3.9429 | air |  |
| 7 | -46.8452 | 0.7251 | 1.7859 / 44.2 | element 4 |
| 8 | 58.8265 | 1.2903 | air |  |
| 9 | 44.9401 | 0.8287 | 1.76182 / 26.52 | element 5 |
| 10 | 20.3125 | 5.8002 | 1.8061 / 40.92 | element 6 |
| 11 | -31.0284 | d11 | air |  |
| 12 | -15.1858 | 0.8028 | 1.63854 / 55.38 | element 7 |
| 13 | -132.6224 | 0.7126 | air |  |
| 14 | -44.0024 | 4.1372 | 1.58144 / 40.75 | element 8 |
| 15 | -16.4796 | d15 | air |  |
| 16 | -111.9759 | 3.1759 | 1.497 / 81.61 | element 9 |
| 17 | -20.6819 | 0.5754 | air |  |
| 18 | -22.9086 | 0.8028 | 1.76182 / 26.52 | element 10 |
| 19 | -49.1414 | 0.1523 | air |  |
| 20 | 49.3308 | 2.47 | 1.618 / 63.33 | element 11 |
| 21 | -67.9405 | d21 | air |  |
| 22 | -44.2904 | 0.5179 | 1.48749 / 70.23 | element 12 |
| 23 | 22.8154 | 1.2 | air |  |
| 24 | infinity | 5.8245 | air | stop |
| 25 | 41.8849 | 1.7003 | 1.69895 / 30.13 | element 13 |
| 26 | -56.5567 | 16.3976 | air |  |
| 27 | 31.4631 | 0.5956 | 1.7725 / 49.6 | element 14 |
| 28 | 18.0432 | 0.6869 | air |  |
| 29 | 29.6834 | 3.5956 | 1.497 / 81.61 | element 15 |
| 30 | -22.1345 | 1.1426 | air |  |
| 31 | -18.6327 | 0.6215 | 1.7495 / 35.28 | element 16 |
| 32 | 30.7321 | 0.192 | air |  |
| 33 | 37.8583 | 2.3906 | 1.497 / 81.61 | element 17 |
| 34 | -37.8583 | 0.3012 | air |  |
| 35 | 29.2036 | 3.8136 | 1.497 / 81.61 | element 18 |
| 36 | -21.5389 | 5.5426 | air |  |
| 37 | infinity | 30.1692 | 1.51633 / 64.14 |  |
| 38 | infinity | 0.7769 | 1.50847 / 61.19 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 12.81 | mm | 0.0512 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 16.4 | mm | 0.0656 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Corrected on 2026-12-30: the radius of surface 22 is -44.2904; LensAtlas had -44.29 before, while
  the patent prints -44.2904; the program split the number in two. Text of the patent, and the same
  glass piece in its sister examples.
- Corrected on 2026-12-30: the thickness of surface 22 is 0.5179; LensAtlas had 4 before, while the
  patent prints 0.5179; the lost end of the radius (04) was taken as the thickness. Text of the
  patent.
