# Reproduction lens, 8 elements, 100 mm

- lens: US4738517A/example-3
- source: US4738517A
- example: Example 3, in text.md
- type: reproduction lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Copying lens with a wide angle of view".
It has 8 elements with spherical surfaces only. The focal length is 100 mm, with a half field of
41.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 41.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.372 | 4.971 | 1.741 / 52.7 | element 1 |
| 2 | 26.532 | 0.123 | air |  |
| 3 | 17.54 | 2.001 | 1.69895 / 30.1 | element 2 |
| 4 | 13.967 | 5.05 | air |  |
| 5 | 90.826 | 2.079 | 1.4645 / 66 | element 3 |
| 6 | -111.706 | 2.714 | 1.6393 / 44.9 | element 4 |
| 7 | 360.541 | 3.076 | air |  |
| 8 | infinity | 3.076 | air | stop |
| 9 | -360.541 | 2.714 | 1.6393 / 44.9 | element 5 |
| 10 | 111.706 | 2.079 | 1.4645 / 66 | element 6 |
| 11 | -90.826 | 5.05 | air |  |
| 12 | -13.967 | 2.001 | 1.69895 / 30.1 | element 7 |
| 13 | -17.54 | 0.123 | air |  |
| 14 | -26.532 | 4.971 | 1.741 / 52.7 | element 8 |
| 15 | -20.372 | 77.862662 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
