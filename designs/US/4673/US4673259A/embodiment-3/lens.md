# Camera lens, 5 elements, 100 mm, f/2.88

- lens: US4673259A/embodiment-3
- source: US4673259A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.88
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Wide angle lens system having short overall
length". It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/2.88, with
a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.591 | 10 | 1.713 / 53.94 | element 1 |
| 2 | 101.43 | 3.3 | air |  |
| 3 | -120.476 | 2.6 | 1.78472 / 25.7 | element 2 |
| 4 | 66.983 | 8.5 | air |  |
| 5 | 70.755 | 8.65 | 1.72342 / 37.99 | element 3 |
| 6 | -84.593 | 6.45 | air |  |
| 7 | 159.862 | 4.3 | 1.58144 / 40.89 | element 4 |
| 8 | 125.386 | 9.5 | air |  |
| 9 | -20.859 | 2.9 | 1.72342 / 37.99 | element 5 |
| 10 | -30.839 | 45.995616 | air | to the image |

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
