# Camera lens, 13 elements, 4.5 mm

- lens: US10838183B2/lens-table-2
- source: US10838183B2
- example: Lens table 2, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Dry objective". It has 13 elements with
spherical surfaces only. The focal length is 4.5 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.52626 | 1.54042 / 54.41 |  |
| 2 | infinity | 0.412 | air |  |
| 3 | -2.9851 | 3.47 | 1.77621 / 49.6 | element 1 |
| 4 | -3.173 | 0.2 | air |  |
| 5 | -6.7497 | 2.453 | 1.57098 / 71.3 | element 2 |
| 6 | -5.4784 | 0.771 | air |  |
| 7 | -45.6337 | 1.2 | 1.64132 / 42.41 | element 3 |
| 8 | 12.9024 | 3.819 | 1.43986 / 94.66 | element 4 |
| 9 | -14.336 | 0.749 | air |  |
| 10 | 85.7763 | 1.5 | 1.61664 / 44.49 | element 5 |
| 11 | 15.5448 | 6.717 | 1.43986 / 94.66 | element 6 |
| 12 | -10.4133 | 0.3 | air |  |
| 13 | 11.828 | 6.821 | 1.43986 / 94.66 | element 7 |
| 14 | -10.5608 | 1.55 | 1.48915 / 70.23 | element 8 |
| 15 | 7.3633 | 4.019 | 1.43986 / 94.66 | element 9 |
| 16 | -29.839 | 0.3 | air |  |
| 17 | 12.5725 | 4.859 | 1.43986 / 94.66 | element 10 |
| 18 | -6.494 | 1 | 1.83945 / 42.74 | element 11 |
| 19 | 7.4458 | 4.57 | air |  |
| 20 | -4.6923 | 1.139 | 1.48915 / 70.23 | element 12 |
| 21 | -8.5 | 0.893 | air |  |
| 22 | -11.0502 | 2.152 | 1.7434 / 32.33 | element 13 |
| 23 | -7.0354 | -23.107392 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 2, 6, 9 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
