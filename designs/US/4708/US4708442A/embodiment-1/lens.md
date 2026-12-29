# Camera lens, 5 elements, 57.9 mm, f/4.7

- lens: US4708442A/embodiment-1
- source: US4708442A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 57.9
- f_number: 4.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Varifocal lens system". It has 5
elements with spherical surfaces only. The focal length is 57.9 mm at f/4.7.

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
| 1 | 14.9797 | 3.0523 | 1.6968 / 55.52 | element 1 |
| 2 | 49.9217 | 1.651 | air |  |
| 3 | -43.5413 | 1.177 | 1.78472 / 25.71 | element 2 |
| 4 | 48.9441 | 2.7464 | air |  |
| 5 | 63.3544 | 3.1692 | 1.70154 / 41.24 | element 3 |
| 6 | -33.4777 | 5.4208 | air |  |
| 7 | infinity | 6.5955 | air | stop |
| 8 | -10.2276 | 1.0648 | 1.7432 / 49.31 | element 4 |
| 9 | -32.0486 | 0.2143 | air |  |
| 10 | -83.898 | 1.1 | 1.834 / 37.16 | element 5 |
| 11 | -29.0152 | 25.208902 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 57.9 | mm | 0.232 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
