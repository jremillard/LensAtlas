# Converter lens, 8 elements, 12 mm, f/2.8

- lens: US5218475A/lens-table-2
- source: US5218475A
- example: Lens table 2, in text.md
- type: converter lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- f_number: 2.8
- half_field_deg: 19.35
- wavelength_um: 0.5876
- reading: program

## Description

A converter lens by Olympus Optical Co., Ltd. from the patent "Attachment lens system". It has 8
elements with spherical surfaces only. The focal length is 12 mm at f/2.8, with a half field of
19.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.5995 | 1.6 | 1.60311 / 60.7 | element 1 |
| 2 | 13.1708 | 2.6 | air |  |
| 3 | -22.7316 | 4 | 1.60311 / 60.7 | element 2 |
| 4 | 16.954 | 5 | 1.5927 / 35.29 | element 3 |
| 5 | -141.3424 | 12.1447 | air |  |
| 6 | infinity | 1.2 | air | stop |
| 7 | 30.9708 | 2.6 | 1.60311 / 60.7 | element 4 |
| 8 | -21.4345 | 1 | air |  |
| 9 | -15.4357 | 1.2 | 1.80518 / 25.43 | element 5 |
| 10 | -22.5564 | 18.7464 | air |  |
| 11 | -35.2138 | 2.4 | 1.60311 / 60.7 | element 6 |
| 12 | -19.9338 | 0.2 | air |  |
| 13 | 20.6973 | 5.4 | 1.53172 / 48.9 | element 7 |
| 14 | -15.2692 | 1.2 | 1.80518 / 25.43 | element 8 |
| 15 | -67.7718 | 20.503398 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.051 | printed | lens table of Lens table 2 in text.md |
| ih | image height of the chief ray, magnitude | 19.35 deg | 4 | mm | 0.08 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
