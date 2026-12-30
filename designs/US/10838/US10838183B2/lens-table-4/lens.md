# Camera lens, 13 elements, 4.5 mm

- lens: US10838183B2/lens-table-4
- source: US10838183B2
- example: Lens table 4, in text.md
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
| 2 | infinity | 0.414 | air |  |
| 3 | -2.9988 | 3.421 | 1.77621 / 49.6 | element 1 |
| 4 | -3.2763 | 0.2 | air |  |
| 5 | -8.1942 | 2.347 | 1.57098 / 71.3 | element 2 |
| 6 | -5.4671 | 0.843 | air |  |
| 7 | -40.3151 | 1.2 | 1.64132 / 42.41 | element 3 |
| 8 | 13.572 | 3.454 | 1.43986 / 94.66 | element 4 |
| 9 | -17.8903 | 0.805 | air |  |
| 10 | -140.6354 | 1.5 | 1.61664 / 44.49 | element 5 |
| 11 | 19.8789 | 6.023 | 1.43986 / 94.66 | element 6 |
| 12 | -9.9326 | 0.3 | air |  |
| 13 | 12.6709 | 6.101 | 1.43986 / 94.66 | element 7 |
| 14 | -12.0308 | 1.55 | 1.48915 / 70.23 | element 8 |
| 15 | 8.5096 | 4.568 | 1.43986 / 94.66 | element 9 |
| 16 | -25.4706 | 0.406 | air |  |
| 17 | 12.674 | 4.515 | 1.49846 / 81.54 | element 10 |
| 18 | -11.5061 | 2.037 | 1.64132 / 42.41 | element 11 |
| 19 | 8.1177 | 2.818 | air |  |
| 20 | -4.5196 | 2.201 | 1.72407 / 41.98 | element 12 |
| 21 | 14.1964 | 3.264 | 1.7434 / 32.33 | element 13 |
| 22 | -8.7132 | -16.965555 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | lens table of Lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 2, 6, 9 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
