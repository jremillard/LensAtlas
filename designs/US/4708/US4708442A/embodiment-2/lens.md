# Camera lens, 4 elements, 48.25 mm, f/4.7

- lens: US4708442A/embodiment-2
- source: US4708442A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.25
- f_number: 4.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Varifocal lens system". It has 4
elements with spherical surfaces only. The focal length is 48.25 mm at f/4.7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.9642 | 4 | 1.7725 / 49.7 | element 1 |
| 2 | 36.5739 | 1.9 | air |  |
| 3 | -61.4312 | 1.5544 | 1.78472 / 25.7 | element 2 |
| 4 | 23.3202 | 2.8475 | air |  |
| 5 | 26.109 | 3.9374 | 1.72343 / 38 | element 3 |
| 6 | -44.2837 | 3.5425 | air |  |
| 7 | infinity | 7.2363 | air | stop |
| 8 | -8.9494 | 1.5544 | 1.50137 / 56.4 | element 4 |
| 9 | -14.7718 | 21.026672 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.25 | mm | 0.193 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
