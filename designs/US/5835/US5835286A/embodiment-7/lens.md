# Camera lens, 8 elements, 50.5 mm, f/1.46

- lens: US5835286A/embodiment-7
- source: US5835286A
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.5
- f_number: 1.46
- half_field_deg: 23.29
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Standard lens system having a large
aperture ratio". It has 8 elements and 2 aspheric surfaces. The focal length is 50.5 mm at f/1.46,
with a half field of 23.29 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.29 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.3183 | 1.9 | 1.53113 / 62.44 | element 1, asphere |
| 2 | 34.6036 | 0.1 | air |  |
| 3 | 27.8357 | 11.3587 | 1.80518 / 25.43 | element 2 |
| 4 | 24.3295 | 2.2463 | air |  |
| 5 | 39.4816 | 1.9 | 1.80518 / 25.43 | element 3 |
| 6 | 19.4051 | 7.3596 | 1.618 / 63.39 | element 4 |
| 7 | 159.7589 | 2.5666 | air |  |
| 8 | infinity | 3.3943 | air | stop |
| 9 | -70.1636 | 1.9 | 1.59551 / 39.21 | element 5 |
| 10 | 32.3298 | 5.9685 | 1.7725 / 49.6 | element 6 |
| 11 | -231.1346 | 0.1 | air |  |
| 12 | 78.2979 | 9.0156 | 1.7725 / 49.6 | element 7 |
| 13 | -47.7298 | 23.0405 | air | asphere |
| 14 | -22.3576 | 1.9 | 1.51728 / 69.56 | element 8 |
| 15 | -125.0438 | 7.056166 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.279E-06 | -5.2925E-09 | 3.1167E-12 | -9.5978E-15 |
| 13 | 0 | 1.4228E-07 | 1.9143E-09 | -1.3915E-11 | 2.6949E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.5 | mm | 0.202 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
