# Wide-angle lens, 8 elements, 1 mm, f/1.24

- lens: US6038085A/embodiment-2
- source: US6038085A
- example: Embodiment 2, in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.24
- half_field_deg: 61.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Fuji Photo Optical Co., Ltd. from the patent "Super wide angle lens". It has 8
elements with spherical surfaces only. The focal length is 1 mm at f/1.24, with a half field of 61.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 61.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.587 | 0.453 | 1.7725 / 49.6 | element 1 |
| 2 | 2.509 | 1.084 | air |  |
| 3 | 12.252 | 0.418 | 1.7725 / 49.6 | element 2 |
| 4 | 1.859 | 2.561 | air |  |
| 5 | -10.397 | 0.418 | 1.7725 / 49.6 | element 3 |
| 6 | 11.159 | 1.46 | 1.84666 / 23.8 | element 4 |
| 7 | -4.77 | 0.767 | air |  |
| 8 | infinity | 1.435 | air | stop |
| 9 | 9.783 | 0.348 | 1.84666 / 23.8 | element 5 |
| 10 | 2.541 | 1.946 | 1.51633 / 64.2 | element 6 |
| 11 | -4.544 | 0.07 | air |  |
| 12 | 4.803 | 0.348 | 1.84666 / 23.8 | element 7 |
| 13 | 2.666 | 1.943 | 1.7725 / 49.6 | element 8 |
| 14 | -7.399 | 1.633 | air |  |
| 15 | infinity | 1.744 | 1.51633 / 64.2 |  |
| 16 | infinity | -0.00263 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
