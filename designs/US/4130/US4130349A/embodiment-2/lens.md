# Camera lens, 5 elements, 1 mm, f/2.8

- lens: US4130349A/embodiment-2
- source: US4130349A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Retrofocus type wide angle lens system".
It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field
of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.06495 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4363 | 0.0473 | 1.51112 / 60.48 | element 1 |
| 2 | 0.432 | 0.3375 | air |  |
| 3 | 0.6541 | 0.3696 | 1.72 / 50.25 | element 2 |
| 4 | -1.4488 | 0.1299 | air |  |
| 5 | -0.5445 | 0.0445 | 1.74077 / 27.79 | element 3 |
| 6 | 1.3184 | 0.0394 | air |  |
| 7 | -0.8118 | 0.069 | 1.755 / 52.35 | element 4 |
| 8 | -0.426 | 0.0034 | air |  |
| 9 | 1.9299 | 0.0656 | 1.735 / 49.82 | element 5 |
| 10 | -2.1588 | 1.069504 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that the automatic stop mechanism is in the air space d4. The middle of the
  space is taken.
