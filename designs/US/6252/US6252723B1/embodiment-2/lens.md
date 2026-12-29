# Wide-angle lens, 8 elements, 1.59 to 2.65 mm, f/7.1 to 16.6

- lens: US6252723B1/embodiment-2
- source: US6252723B1
- example: Embodiment 2, in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.59 to 2.65
- f_number: 7.1 to 16.6
- half_field_deg: 56.8 to 18.85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Objective optical system". It has 8
elements with spherical surfaces only. The focal length is 1.59 to 2.65 mm at f/7.1 to 16.6, with a
half field of 56.8 to 18.85 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | object distance | d10 | d12 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1.59 | 7.1 | 56.8 | 14 | 0.35 | 2.07319 | 0.003375 |
| 2 | 2.65 | 16.6 | 18.85 | 2.5 | 1.92319 | 0.5 | 0.036922 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.883 / 40.78 | element 1 |
| 2 | 0.8683 | 0.5046 | air |  |
| 3 | infinity | 0.62 | 1.51633 / 64.14 |  |
| 4 | infinity | 0.03 | air |  |
| 5 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 6 | infinity | 0.2545 | air |  |
| 7 | 1.2262 | 0.5702 | 1.90135 / 31.55 | element 2 |
| 8 | 0.6244 | 0.8714 | 1.58913 / 61.14 | element 3 |
| 9 | -1.4901 | 0.05 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -2.1064 | 0.35 | 1.883 / 40.76 | element 4 |
| 12 | 5.4229 | d12 | air |  |
| 13 | 8.2464 | 0.7638 | 1.7725 / 49.6 | element 5 |
| 14 | -4.2025 | 0.1 | air |  |
| 15 | 3.5102 | 0.9246 | 1.6516 / 58.55 | element 6 |
| 16 | infinity | 0.4526 | air |  |
| 17 | -4.4938 | 0.3 | 1.84666 / 23.78 | element 7 |
| 18 | 4.9157 | 0.7487 | 1.54072 / 47.23 | element 8 |
| 19 | -5.4931 | 1.951 | air |  |
| 20 | infinity | 2 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.59 | mm | 0.00636 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 2.65 | mm | 0.0106 | printed | lens table of Embodiment 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | position 1, 56.8 deg | 1.2 | mm | 0.024 | printed | lens table of Embodiment 2 in text.md |
| ih_2 | image height of the chief ray, magnitude | position 2, 18.85 deg | 1.2 | mm | 0.024 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints an image height of 1.2 mm for both positions.
