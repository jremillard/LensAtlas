# Reproduction lens, 8 elements, 100 mm

- lens: US4738517A/example-1
- source: US4738517A
- example: Example 1, in text.md
- type: reproduction lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 41.5
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Copying lens with a wide angle of view".
It has 8 elements with spherical surfaces only. The focal length is 100 mm, with a half field of
41.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 41.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.546 | 4.847 | 1.741 / 52.7 | element 1 |
| 2 | 26.047 | 0.183 | air |  |
| 3 | 16.447 | 2.001 | 1.69895 / 30.1 | element 2 |
| 4 | 13.48 | 5.879 | air |  |
| 5 | 87.291 | 2.046 | 1.47069 / 67.4 | element 3 |
| 6 | -95.836 | 2.708 | 1.62374 / 47.1 | element 4 |
| 7 | 302.589 | 2.752 | air |  |
| 8 | infinity | 2.752 | air | stop |
| 9 | -302.589 | 2.708 | 1.62374 / 47.1 | element 5 |
| 10 | 95.836 | 2.046 | 1.47069 / 67.4 | element 6 |
| 11 | -87.291 | 5.879 | air |  |
| 12 | -13.48 | 2.001 | 1.69895 / 30.1 | element 7 |
| 13 | -16.447 | 0.183 | air |  |
| 14 | -26.047 | 4.847 | 1.741 / 52.7 | element 8 |
| 15 | -20.546 | 77.074537 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
