# Camera lens, 9 elements, 16.67 mm, f/1.44

- lens: US6621641B2/embodiment-2
- source: US6621641B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.67
- f_number: 1.44
- half_field_deg: 18.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retro-focus-type camera lens". It has
9 elements with spherical surfaces only. The focal length is 16.67 mm at f/1.44, with a half field
of 18.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.6 | 6 | 1.75729 / 43.5 | element 1 |
| 2 | 194.46 | 0.2 | air |  |
| 3 | 48.56 | 1.64 | 1.49027 / 70.3 | element 2 |
| 4 | 18.23 | 6.67 | air |  |
| 5 | -79.44 | 1.51 | 1.48996 / 80 | element 3 |
| 6 | 16.15 | 36.26 | air |  |
| 7 | infinity | 24.19 | air | stop |
| 8 | -143.68 | 4.68 | 1.50258 / 54.3 | element 4 |
| 9 | -40.74 | 0.36 | air |  |
| 10 | -2678.29 | 2.13 | 1.84413 / 42.7 | element 5 |
| 11 | 41.18 | 7.87 | 1.497 / 81.5 | element 6 |
| 12 | -67.56 | 0.2 | air |  |
| 13 | 62.84 | 7.35 | 1.603 / 65.4 | element 7 |
| 14 | -43.51 | 2.28 | 1.84101 / 42.1 | element 8 |
| 15 | -110.92 | 0.2 | air |  |
| 16 | 38.46 | 6.19 | 1.43425 / 95 | element 9 |
| 17 | -103.02 | 0 | air |  |
| 18 | infinity | 33 | 1.60859 / 46.5 |  |
| 19 | infinity | 13.2 | 1.51633 / 64.1 |  |
| 20 | infinity | 6.811189 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.67 | mm | 0.0667 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface with power |  | 53.01 | mm | 0.212 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
