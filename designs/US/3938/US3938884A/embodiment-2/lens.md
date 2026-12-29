# Camera lens, 7 elements, 1 mm, f/1.2

- lens: US3938884A/embodiment-2
- source: US3938884A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.2
- half_field_deg: 21.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large aperture photographic lens
system". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/1.2, with a
half field of 21.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8135 | 0.0887 | 1.8061 / 40.9 | element 1 |
| 2 | 2.8782 | 0.0023 | air |  |
| 3 | 0.4419 | 0.1071 | 1.8061 / 40.9 | element 2 |
| 4 | 0.6246 | 0.0339 | air |  |
| 5 | 0.6965 | 0.0268 | 1.78472 / 25.7 | element 3 |
| 6 | 0.2948 | 0.3262 | air |  |
| 7 | -0.346 | 0.0268 | 1.78472 / 25.7 | element 4 |
| 8 | 2.6761 | 0.1178 | 1.8061 / 40.9 | element 5 |
| 9 | -0.6001 | 0.0018 | air |  |
| 10 | -1.642 | 0.1184 | 1.7859 / 44.2 | element 6 |
| 11 | -0.563 | 0.0023 | air |  |
| 12 | 1.7856 | 0.0513 | 1.79952 / 42.2 | element 7 |
| 13 | -5.3612 | 0.691682 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.691 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives a full angle of about 43 degrees for the lenses of this invention, not for
  this table alone.
