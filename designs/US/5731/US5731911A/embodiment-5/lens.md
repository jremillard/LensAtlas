# Reproduction lens, 8 elements, 141 to 134.8 mm, f/11 to 10.5

- lens: US5731911A/embodiment-5
- source: US5731911A
- example: Embodiment 5, in text.md
- type: reproduction lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 141 to 134.8
- f_number: 11 to 10.5
- half_field_deg: not given
- magnification: -0.1429 to -0.1333
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 8 elements with
spherical surfaces only. The focal length is 141 to 134.8 mm at f/11 to 10.5. It is used at a
magnification of -0.1429 to -0.1333. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d4 | d11 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 141 | 11 | not given | 1252.43 | -0.1429 | 2.6 | 22 | 47.41 | 0.01014299 |
| 2 | 134.8 | 10.5 | not given | 1252.462 | -0.1333 | 6.03 | 18.81 | 47.18 | -0.004808395 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.09 | 4.41 | 1.5407 / 47.2 | element 1 |
| 2 | -86.1 | 2.6 | 1.805 / 41 | element 2 |
| 3 | 24.99 | 1.3 | air |  |
| 4 | infinity | d4 | air | stop |
| 5 | 19.07 | 7 | 1.5111 / 60.5 | element 3 |
| 6 | -22.21 | 2.2 | 1.805 / 41 | element 4 |
| 7 | -56.68 | 12.55 | air |  |
| 8 | 103.13 | 6.55 | 1.74 / 28.3 | element 5 |
| 9 | -44 | 1.91 | air |  |
| 10 | -15.88 | 3.5 | 1.805 / 41 | element 6 |
| 11 | 202.87 | d11 | air |  |
| 12 | -43.15 | 2.01 | 1.7883 / 47.3 | element 7 |
| 13 | 863.09 | 1.01 | air |  |
| 14 | 84.49 | 5.03 | 1.5927 / 35.5 | element 8 |
| 15 | -68.99 | d15 | air |  |
| 16 | infinity | 3 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 141 | mm | 0.564 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 134.8 | mm | 0.539 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification -0.14285714285714285 and -0.13333333333333333 but no object
  distance. The object distance and the last thickness are calculated from it.
