# Camera lens, 9 elements, 1 mm, f/2

- lens: US4188092A/example-4
- source: US4188092A
- example: Example 4, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Retrofocus type wide-angle objective lens".
It has 9 elements with spherical surfaces only. The focal length is 1 mm at f/2, with a half field
of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.0386 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9079 | 0.1509 | 1.6935 / 53.2 | element 1 |
| 2 | 6.6761 | 0.007 | air |  |
| 3 | 1.2535 | 0.0526 | 1.53172 / 48.9 | element 2 |
| 4 | 0.4221 | 0.1601 | air |  |
| 5 | 0.8363 | 0.0842 | 1.8061 / 40.9 | element 3 |
| 6 | 1.664 | 0.094 | air |  |
| 7 | 3.5789 | 0.0351 | 1.58921 / 41.1 | element 4 |
| 8 | 0.5181 | 0.1686 | air |  |
| 9 | 1.5972 | 0.3611 | 1.80518 / 25.4 | element 5 |
| 10 | -4.6263 | 0.0772 | air |  |
| 11 | 36.1202 | 0.1719 | 1.7725 / 49.6 | element 6 |
| 12 | -0.7118 | 0.0558 | air |  |
| 13 | -0.7948 | 0.0351 | 1.80518 / 25.4 | element 7 |
| 14 | 1.7791 | 0.0714 | air |  |
| 15 | -1.5582 | 0.0807 | 1.6968 / 55.5 | element 8 |
| 16 | -0.8083 | 0.0053 | air |  |
| 17 | 8.4093 | 0.1193 | 1.6968 / 55.5 | element 9 |
| 18 | -1.0326 | 1.287651 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Field: the text gives F/2 and a full angle of about 75 degrees for the lenses of this invention,
  not for this table alone.
- Stop: the text says that it is between the second and the third lens group. The middle of the
  space is taken.
