# Camera lens, 13 elements, 53.73 mm, f/3.5

- lens: US9829681B2/embodiment-1
- source: US9829681B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 53.73
- f_number: 3.5
- half_field_deg: 14.26
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 13 elements with spherical surfaces only. The focal length is 53.73 mm
at f/3.5, with a half field of 14.26 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.26 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.481 | 3.23 | 1.6516 / 58.5 | element 1 |
| 2 | -79.222 | 0.15 | air |  |
| 3 | 21.104 | 3.68 | 1.62299 / 58.2 | element 2 |
| 4 | -34.926 | 1.3 | 1.84666 / 23.8 | element 3 |
| 5 | 71.129 | 0.93 | air |  |
| 6 | 98.063 | 1 | 1.834 / 37.2 | element 4 |
| 7 | 13.481 | 2.53 | air |  |
| 8 | -17.717 | 1.1 | 1.762 / 40.1 | element 5 |
| 9 | 19.466 | 2.94 | 1.84666 / 23.8 | element 6 |
| 10 | -34.587 | 8.52 | air |  |
| 11 | infinity | 1.2 | air | stop |
| 12 | -233.884 | 1.94 | 1.788 / 47.4 | element 7 |
| 13 | -25.391 | 1.09 | air |  |
| 14 | 40.302 | 2.74 | 1.6968 / 55.5 | element 8 |
| 15 | -18.763 | 1.2 | 1.6727 / 32.1 | element 9 |
| 16 | -1222.568 | 1.53 | air |  |
| 17 | -38.346 | 1.22 | 1.84666 / 23.8 | element 10 |
| 18 | -20.374 | 1 | 1.691 / 54.8 | element 11 |
| 19 | 57.221 | 12.97 | air |  |
| 20 | 34.413 | 5.15 | 1.60311 / 60.6 | element 12 |
| 21 | -25.255 | 2.05 | air |  |
| 22 | -20.82 | 1.24 | 1.84666 / 23.8 | element 13 |
| 23 | 483.717 | 17.69 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 53.73 | mm | 0.215 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 17.69 | mm | 0.0708 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 10, 16, 19 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
