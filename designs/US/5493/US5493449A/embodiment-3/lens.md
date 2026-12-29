# Camera lens, 4 elements, 10 mm

- lens: US5493449A/embodiment-3
- source: US5493449A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imagery lens system". It has 4
elements with spherical surfaces only. The focal length is 10 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.1092 behind surface 6, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.9526 | 0.8025 | 1.7725 / 49.6 | element 1 |
| 2 | -31.6014 | 0.3761 | air |  |
| 3 | -7.7807 | 0.2669 | 1.61293 / 36.9 | element 2 |
| 4 | 5.1241 | 0.1893 | air |  |
| 5 | -8.6922 | 0.2427 | 1.64769 / 33.9 | element 3 |
| 6 | 4.4087 | 0.2184 | air |  |
| 7 | 7.5426 | 1.4365 | 1.7725 / 49.6 | element 4 |
| 8 | -4.838 | 8.497509 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: it stands between the third and the fourth lens.
