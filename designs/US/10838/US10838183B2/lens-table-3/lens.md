# Camera lens, 13 elements, 4.5 mm

- lens: US10838183B2/lens-table-3
- source: US10838183B2
- example: Lens table 3, in text.md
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
| 2 | infinity | 0.47 | air |  |
| 3 | -2.5241 | 3.049 | 1.77621 / 49.6 | element 1 |
| 4 | -2.7056 | 0.2 | air |  |
| 5 | -23.066 | 1.991 | 1.43985 / 94.93 | element 2 |
| 6 | -10.6072 | 0.94 | air |  |
| 7 | -698.7307 | 1.2 | 1.64132 / 42.41 | element 3 |
| 8 | 12.9772 | 3.01 | 1.43985 / 94.93 | element 4 |
| 9 | -20.4682 | 0.867 | air |  |
| 10 | -1734.7605 | 1.5 | 1.64132 / 42.41 | element 5 |
| 11 | 17.2319 | 6.133 | 1.43985 / 94.93 | element 6 |
| 12 | -9.6242 | 0.196 | air |  |
| 13 | 34.1927 | 2.402 | 1.43985 / 94.93 | element 7 |
| 14 | -39.0636 | 0.196 | air |  |
| 15 | 27.0695 | 1.55 | 1.74435 / 52.64 | element 8 |
| 16 | 8.4461 | 5.301 | 1.43985 / 94.93 | element 9 |
| 17 | -18.1577 | 3.648 | air |  |
| 18 | 10.0874 | 5.38 | 1.57098 / 71.3 | element 10 |
| 19 | -9.8031 | 1 | 1.64132 / 42.41 | element 11 |
| 20 | 5.6909 | 2.985 | air |  |
| 21 | -4.8862 | 1.129 | 1.75844 / 52.32 | element 12 |
| 22 | -28.3272 | 1.985 | air |  |
| 23 | -12.2198 | 2.351 | 1.74341 / 32.26 | element 13 |
| 24 | -6.6782 | -21.699401 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | lens table of Lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 2, 6, 9 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
