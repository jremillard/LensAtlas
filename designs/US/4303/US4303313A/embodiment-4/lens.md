# Camera lens, 4 elements, 100 mm, f/3.5

- lens: US4303313A/embodiment-4
- source: US4303313A
- example: Embodiment 4, in text.md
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
- Stop: 8.005 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.975 | 9.66 | 1.691 / 54.84 | element 1 |
| 2 | 80.927 | 3.07 | air |  |
| 3 | -132.851 | 2.96 | 1.74077 / 27.79 | element 2 |
| 4 | 58.815 | 8.03 | air |  |
| 5 | 54.074 | 7.68 | 1.60311 / 60.7 | element 3 |
| 6 | -79.364 | 16.01 | air |  |
| 7 | -19.696 | 3.24 | 1.691 / 54.84 | element 4 |
| 8 | -31.503 | 46.849494 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Field: the text gives F/3.5 and a full angle of about 60 degrees for the lenses of this invention,
  not for this table alone.
- Stop: the text says that it is in front of the last lens. The middle of the space is taken.
