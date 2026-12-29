# Camera lens, 8 elements, 54.999 mm, f/1.43

- lens: US5835286A/embodiment-4
- source: US5835286A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 54.999
- f_number: 1.43
- half_field_deg: 28.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Standard lens system having a large
aperture ratio". It has 8 elements with spherical surfaces only. The focal length is 54.999 mm at
f/1.43, with a half field of 28.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.6506 | 5.7896 | 1.7865 / 50 | element 1 |
| 2 | 140.5434 | 0.1705 | air |  |
| 3 | 28.9105 | 5.4255 | 1.72916 / 54.68 | element 2 |
| 4 | 51.5275 | 1.8949 | air |  |
| 5 | 111.5667 | 2 | 1.68893 / 31.08 | element 3 |
| 6 | 20.9459 | 7.0373 | air |  |
| 7 | infinity | 5.0799 | air | stop |
| 8 | -30.2712 | 2.573 | 1.60323 / 42.32 | element 4 |
| 9 | -290.1994 | 4.9666 | 1.713 / 53.84 | element 5 |
| 10 | -42.2289 | 0.84527 | air |  |
| 11 | 33.6138 | 7.6346 | 1.497 / 81.61 | element 6 |
| 12 | -83.5858 | 9.7135 | air |  |
| 13 | 97.2164 | 7.395 | 1.51633 / 64.15 | element 7 |
| 14 | -287.1247 | 11.4744 | air |  |
| 15 | -21.7685 | 2 | 1.58267 / 46.33 | element 8 |
| 16 | -62.2163 | 7.019946 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 54.999 | mm | 0.22 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
