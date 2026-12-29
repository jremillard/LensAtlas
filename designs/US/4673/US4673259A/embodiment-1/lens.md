# Camera lens, 5 elements, 100 mm, f/2.88

- lens: US4673259A/embodiment-1
- source: US4673259A
- example: Embodiment 1, in text.md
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
| 1 | 33.795 | 9 | 1.713 / 53.94 | element 1 |
| 2 | 100.845 | 3.01 | air |  |
| 3 | -123.955 | 2.47 | 1.7847 / 26.06 | element 2 |
| 4 | 87.061 | 10.68 | air |  |
| 5 | 70.853 | 8.97 | 1.72 / 42.02 | element 3 |
| 6 | -92.082 | 6.84 | air |  |
| 7 | 146.303 | 4.1 | 1.54072 / 47.2 | element 4 |
| 8 | 99.512 | 9.92 | air |  |
| 9 | -21.515 | 2.9 | 1.72342 / 37.99 | element 5 |
| 10 | -33.135 | 44.570744 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
