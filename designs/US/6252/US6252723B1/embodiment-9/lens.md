# Wide-angle lens, 6 elements, 1.97 to 2.52 mm, f/9.2 to 15.6

- lens: US6252723B1/embodiment-9
- source: US6252723B1
- example: Embodiment 9, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.97 to 2.52
- f_number: 9.2 to 15.6
- half_field_deg: 64.95 to 28.15
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Objective optical system". It has 6
elements with spherical surfaces only. The focal length is 1.97 to 2.52 mm at f/9.2 to 15.6, with a
half field of 64.95 to 28.15 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

| position | focal length | F-number | half field (deg) | object distance | d10 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 1.97 | 9.2 | 64.95 | 15 | 0.2 | 2.74757 | 0.007804 |
| 2 | 2.52 | 15.6 | 28.15 | 2 | 2.69967 | 0.25 | 0.012707 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.883 / 40.78 | element 1 |
| 2 | 1.0945 | 0.8692 | air |  |
| 3 | infinity | 0.4 | 1.52287 / 59.89 |  |
| 4 | infinity | 0.03 | air |  |
| 5 | infinity | 0.62 | 1.514 / 75 |  |
| 6 | infinity | 0.1 | air |  |
| 7 | 2.1389 | 0.5 | 1.883 / 40.76 | element 2 |
| 8 | 1.0592 | 1.4605 | 1.6393 / 44.87 | element 3 |
| 9 | -2.1142 | 0.1 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -59.6121 | 0.3 | 1.883 / 40.76 | element 4 |
| 12 | 3.8932 | d12 | air |  |
| 13 | 4.3415 | 1.5693 | 1.7725 / 49.6 | element 5 |
| 14 | -2.1637 | 0.281 | 1.90135 / 31.55 | element 6 |
| 15 | -7.3937 | 3.4307 | air |  |
| 16 | infinity | 1.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.25 | 1.51633 / 64.14 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.97 | mm | 0.00788 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 2.52 | mm | 0.0101 | printed | lens table of Embodiment 9 in text.md |
| ih_1 | image height of the chief ray, magnitude | position 1, 64.95 deg | 1.61 | mm | 0.0322 | printed | lens table of Embodiment 9 in text.md |
| ih_2 | image height of the chief ray, magnitude | position 2, 28.15 deg | 1.61 | mm | 0.0322 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints an image height of 1.61 mm for both positions.
