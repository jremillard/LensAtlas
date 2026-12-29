# Camera lens, 5 elements, 7.64 mm, f/3.44

- lens: US5657170A/example-4
- source: US5657170A
- example: Example 4, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.64
- f_number: 3.44
- half_field_deg: 22.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Photographic lens apparatus". It has
5 elements with spherical surfaces only. The focal length is 7.64 mm at f/3.44, with a half field of
22.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 2 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.3 | air |  |
| 2 | infinity | 0.4 | air | stop |
| 3 | 8.263 | 1.2 | 1.8061 / 40.7 | element 1 |
| 4 | -11.305 | 0.82 | air |  |
| 5 | -6.702 | 0.61 | 1.80518 / 25.5 | element 2 |
| 6 | 5.92 | 0.81 | air |  |
| 7 | -6.9 | 2.76 | 1.8042 / 46.5 | element 3 |
| 8 | -5.644 | 0.15 | air |  |
| 9 | 13.598 | 0.6 | 1.84666 / 23.8 | element 4 |
| 10 | 6.833 | 3.6 | 1.7725 / 49.6 | element 5 |
| 11 | -9.899 | 1 | air |  |
| 12 | infinity | 3.62 | 1.5168 / 64.2 |  |
| 13 | infinity | 3.143278 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.64 | mm | 0.0306 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
