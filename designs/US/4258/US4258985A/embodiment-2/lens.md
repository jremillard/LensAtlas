# Camera lens, 8 elements, 100 mm, f/1.8

- lens: US4258985A/embodiment-2
- source: US4258985A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.8
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Inverted telephoto type wide angle
lens system". It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/1.8,
with a half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 7.25 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1603.62 | 13.5 | 1.6935 / 53.61 | element 1 |
| 2 | -702.33 | 0.52 | air |  |
| 3 | 104.85 | 6 | 1.5168 / 64.22 | element 2 |
| 4 | 54.7 | 12 | air |  |
| 5 | 102.95 | 6 | 1.5168 / 64.22 | element 3 |
| 6 | 51.73 | 30.72 | air |  |
| 7 | 128.36 | 40 | 1.8061 / 40.83 | element 4 |
| 8 | -297.73 | 14.5 | air |  |
| 9 | -233.61 | 10.97 | 1.7725 / 50.14 | element 5 |
| 10 | -84.12 | 8.6 | air |  |
| 11 | -79.66 | 10.65 | 1.8052 / 25.21 | element 6 |
| 12 | 191.7 | 7 | air |  |
| 13 | -291.2 | 12 | 1.7725 / 50.14 | element 7 |
| 14 | -85.05 | 0.52 | air |  |
| 15 | 1349.13 | 13.04 | 1.6968 / 55.8 | element 8 |
| 16 | -121.66 | 128.810817 | air | to the image |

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
- Stop: the text says that it is next to the lens L5, on the object side of it. The middle of the
  space is taken.
