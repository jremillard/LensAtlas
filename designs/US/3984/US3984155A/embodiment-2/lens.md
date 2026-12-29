# Camera lens, 7 elements, 1 mm, f/1.4

- lens: US3984155A/embodiment-2
- source: US3984155A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.4
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Compact lens system having a long back
focal length and a large relative aperture". It has 7 elements with spherical surfaces only. The
focal length is 1 mm at f/1.4, with a half field of 22.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.17235 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8616 | 0.074 | 1.8061 / 40.9 | element 1 |
| 2 | 3.0764 | 0.0023 | air |  |
| 3 | 0.419 | 0.0879 | 1.8061 / 40.9 | element 2 |
| 4 | 0.6568 | 0.0454 | air |  |
| 5 | 0.7284 | 0.0261 | 1.78472 / 25.7 | element 3 |
| 6 | 0.2785 | 0.3447 | air |  |
| 7 | -0.2912 | 0.0265 | 1.78472 / 25.7 | element 4 |
| 8 | -0.7232 | 0.0676 | 1.8061 / 40.9 | element 5 |
| 9 | -0.4339 | 0.0019 | air |  |
| 10 | -0.7859 | 0.0919 | 1.713 / 53.9 | element 6 |
| 11 | -0.4251 | 0.0023 | air |  |
| 12 | 1.8635 | 0.0577 | 1.713 / 53.9 | element 7 |
| 13 | -2.2793 | 0.738704 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.7391 | mm | 0.00296 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives a full angle of about 45 degrees for the lenses of this invention, not for
  this table alone.
- Stop: the text calls surface 7 the one immediately after the stop. The middle of the space is
  taken.
