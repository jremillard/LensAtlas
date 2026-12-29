# Camera lens, 6 elements, 100 mm, f/1.8

- lens: US4106854A/embodiment-2
- source: US4106854A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system having a large
aperture ratio". It has 6 elements with spherical surfaces only. The focal length is 100 mm at
f/1.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 11.9035 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.21 | 7.759 | 1.72 / 43.7 | element 1 |
| 2 | 443.523 | 0.247 | air |  |
| 3 | 42.952 | 10.676 | 1.72342 / 37.95 | element 2 |
| 4 | 87.621 | 2.956 | air |  |
| 5 | 133.974 | 3.05 | 1.80518 / 25.43 | element 3 |
| 6 | 30.744 | 23.807 | air |  |
| 7 | -29.197 | 2.355 | 1.74 / 28.29 | element 4 |
| 8 | -5414.711 | 9.17 | 1.8061 / 40.92 | element 5 |
| 9 | -38.508 | 0.382 | air |  |
| 10 | 319.82 | 6.465 | 1.72 / 42.08 | element 6 |
| 11 | -80.42 | 72.620253 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Aperture: the text gives F/1.8 for the lenses of this invention, not for this table alone.
- Stop: the text says that it is between the two negative meniscus components. The middle of the
  space is taken.
