# Camera lens, 10 elements, 100 mm, f/2

- lens: US4382662A/embodiment-1
- source: US4382662A
- example: Embodiment 1 in text.md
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
- Stop: 5.49 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 463.8 | 14.8 | 1.6935 / 53.4 | element 1 |
| 2 | 3128.72 | 0.4 | air |  |
| 3 | 116.14 | 6.1 | 1.5168 / 64.1 | element 2 |
| 4 | 49.77 | 20.78 | air |  |
| 5 | 132.28 | 9.2 | 1.4875 / 70.1 | element 3 |
| 6 | 58.18 | 13.21 | air |  |
| 7 | 469.04 | 55.47 | 1.8075 / 35.5 | element 4 |
| 8 | -487.54 | 10.98 | air |  |
| 9 | 175.69 | 8.82 | 1.8052 / 25.4 | element 5 |
| 10 | 329.4 | 12.34 | air |  |
| 11 | 568.16 | 18.34 | 1.7725 / 49.8 | element 6 |
| 12 | -114.45 | 1.13 | air |  |
| 13 | -195.35 | 6.72 | 1.8052 / 25.4 | element 7 |
| 14 | 135.98 | 7.95 | air |  |
| 15 | -516.94 | 4.51 | 1.8052 / 25.4 | element 8 |
| 16 | 2684.77 | 13.61 | 1.7725 / 49.8 | element 9 |
| 17 | -120.56 | 0.4 | air |  |
| 18 | 1145.38 | 13.5 | 1.6968 / 55.5 | element 10 |
| 19 | -178.15 | 151.343 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness of the last element is missing in the printed table; 13.5 mm is taken, with which
  the focal length is 100.00 mm. It is not a printed number.
- Stop: the text says that it is between the surfaces r8 and r9. The middle of the space is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
