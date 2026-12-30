# Telephoto lens, 4 elements, 1 mm, f/2.1

- lens: US5270825A/embodiment-6
- source: US5270825A
- example: Embodiment 6, in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.1
- half_field_deg: 6.49
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Imaging optical system having a moire
elimination effect". It has 4 elements with spherical surfaces only. The focal length is 1 mm at
f/2.1, with a half field of 6.49 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.489 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0263 | air | stop |
| 2 | infinity | 0.0876 | 1.51633 / 64.15 |  |
| 3 | infinity | 0.1926 | air |  |
| 4 | infinity | 0.0876 | 1.51633 / 64.15 |  |
| 5 | infinity | 0.0963 | air |  |
| 6 | 0.6241 | 0.1734 | 1.7859 / 44.18 | element 1 |
| 7 | -1.9996 | 0.0438 | air |  |
| 8 | -0.8841 | 0.07 | 1.78472 / 25.71 | element 2 |
| 9 | 0.6177 | 0.0832 | air |  |
| 10 | -5.4879 | 0.1165 | 1.883 / 40.78 | element 3 |
| 11 | -1.0629 | 0.0394 | air |  |
| 12 | -29.7088 | 0.0787 | 1.697 / 48.51 | element 4 |
| 13 | -0.9127 | 0.757138 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
