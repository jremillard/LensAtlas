# Camera lens, 10 elements, 100 mm, f/2

- lens: US4382662A/embodiment-2
- source: US4382662A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Co., Ltd. from the patent "Inverted telephoto type wide angle lens
system". It has 10 elements with spherical surfaces only. The focal length is 100 mm at f/2, with a
half field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 5.355 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 412.3 | 14.8 | 1.6935 / 53.4 | element 1 |
| 2 | 1754.24 | 0.4 | air |  |
| 3 | 124.08 | 7 | 1.5168 / 64.1 | element 2 |
| 4 | 50.79 | 23.62 | air |  |
| 5 | 116.17 | 10.07 | 1.5168 / 64.1 | element 3 |
| 6 | 55.77 | 16.4 | air |  |
| 7 | 401.89 | 50.3 | 1.8075 / 35.5 | element 4 |
| 8 | -486.7 | 10.71 | air |  |
| 9 | 194.98 | 9.18 | 1.8052 / 25.4 | element 5 |
| 10 | 343.6 | 10.15 | air |  |
| 11 | 539.68 | 18.2 | 1.7883 / 47.3 | element 6 |
| 12 | -110.7 | 0.5 | air |  |
| 13 | -186.42 | 7.7 | 1.8052 / 25.4 | element 7 |
| 14 | 137.97 | 7.34 | air |  |
| 15 | -427.68 | 4.31 | 1.8052 / 25.4 | element 8 |
| 16 | 1516.58 | 13.51 | 1.7725 / 49.8 | element 9 |
| 17 | -114.41 | 0.4 | air |  |
| 18 | 1139.17 | 13.5 | 1.6968 / 55.5 | element 10 |
| 19 | -188.76 | 151.8145 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness of the last element is missing in the printed table; 13.5 mm is taken, with which
  the focal length is 100.09 mm. It is not a printed number.
- Stop: the text says that it is between the surfaces r8 and r9. The middle of the space is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
