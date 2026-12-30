# Camera lens, 13 elements, 4.5 mm

- lens: US10838183B2/lens-table-1
- source: US10838183B2
- example: Lens table 1, in text.md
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
| 2 | infinity | 0.411 | air |  |
| 3 | -3.0339 | 3.681 | 1.77621 / 49.6 | element 1 |
| 4 | -3.3487 | 0.2 | air |  |
| 5 | -7.2937 | 2.241 | 1.57098 / 71.3 | element 2 |
| 6 | -5.5255 | 0.766 | air |  |
| 7 | -45.764 | 1.2 | 1.64132 / 42.41 | element 3 |
| 8 | 12.7782 | 3.875 | 1.43986 / 94.66 | element 4 |
| 9 | -14.198 | 0.742 | air |  |
| 10 | 71.1197 | 1.5 | 1.61664 / 44.49 | element 5 |
| 11 | 15.0477 | 6.788 | 1.43986 / 94.66 | element 6 |
| 12 | -10.4578 | 0.3 | air |  |
| 13 | 11.6236 | 6.847 | 1.43986 / 94.66 | element 7 |
| 14 | -10.3782 | 1.55 | 1.48915 / 70.23 | element 8 |
| 15 | 6.6859 | 4.219 | 1.43986 / 94.66 | element 9 |
| 16 | -32.513 | 0.3 | air |  |
| 17 | 13.9497 | 4.787 | 1.49846 / 81.54 | element 10 |
| 18 | -6.1667 | 1 | 1.88815 / 40.76 | element 11 |
| 19 | 7.744 | 3.857 | air |  |
| 20 | -4.5391 | 1.541 | 1.51825 / 64.14 | element 12 |
| 21 | -9.3597 | 0.873 | air |  |
| 22 | -12.8369 | 2.219 | 1.7434 / 32.33 | element 13 |
| 23 | -7.2219 | -23.111339 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 2, 6, 9 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
