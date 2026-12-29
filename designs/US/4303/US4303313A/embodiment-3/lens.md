# Camera lens, 4 elements, 100 mm, f/3.5

- lens: US4303313A/embodiment-3
- source: US4303313A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 4
elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of 30
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 8.51 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.696 | 9.41 | 1.6935 / 53.23 | element 1 |
| 2 | 80.265 | 3.22 | air |  |
| 3 | -135.051 | 2.95 | 1.78472 / 25.71 | element 2 |
| 4 | 73.938 | 8.58 | air |  |
| 5 | 56.077 | 7.39 | 1.6228 / 57.06 | element 3 |
| 6 | -88.905 | 17.02 | air |  |
| 7 | -19.867 | 4.09 | 1.691 / 54.84 | element 4 |
| 8 | -33.215 | 44.839203 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Field: the text gives F/3.5 and a full angle of about 60 degrees for the lenses of this invention,
  not for this table alone.
- Stop: the text says that it is in front of the last lens. The middle of the space is taken.
