# Camera lens, 5 elements, 100 mm, f/3.5

- lens: US4576448A/embodiment-7
- source: US4576448A
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system for compact
cameras". It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with
a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.4578 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.267 | 10.6334 | 1.841 / 43.23 | element 1 |
| 2 | 71.1567 | 4.9483 | air |  |
| 3 | -211.9667 | 3.4483 | 1.71736 / 29.51 | element 2 |
| 4 | 35.1359 | 2.5545 | air |  |
| 5 | 42.5678 | 9.3717 | 1.717 / 47.94 | element 3 |
| 6 | -5122.0812 | 6.9156 | air |  |
| 7 | 103.8046 | 23.1784 | 1.5988 / 40 | element 4 |
| 8 | -49.0515 | 5.969 | air |  |
| 9 | -29.9591 | 3.6149 | 1.6639 / 39.32 | element 5 |
| 10 | -152.3278 | 43.021812 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Field: the text gives F/3.5 and a full angle of about 70 degrees for the lenses of this invention,
  not for this table alone.
- Stop: the text says that it is in front of the fourth lens. The middle of the space is taken.
