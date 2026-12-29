# Camera lens, 18 elements, 14.9 mm, f/2

- lens: US5978150A/table-17
- source: US5978150A
- example: Table 17, in text.md
- type: camera lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.9
- f_number: 2
- half_field_deg: 20.24
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens". It has 18 elements with spherical
surfaces only. The focal length is 14.9 mm at f/2, with a half field of 20.24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.24 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.5168 / 64.1 |  |
| 2 | infinity | 2 | air |  |
| 3 | 52.027 | 1.5 | 1.80518 / 25.3 | element 1 |
| 4 | 30.5 | 7 | 1.6172 / 54 | element 2 |
| 5 | 131.933 | 0.2 | air |  |
| 6 | 33.143 | 5 | 1.62374 / 47.1 | element 3 |
| 7 | 94.758 | 1.089 | air |  |
| 8 | 38.096 | 1.1 | 1.713 / 53.9 | element 4 |
| 9 | 16.334 | 4.151 | air |  |
| 10 | 355.229 | 1.1 | 1.77279 / 49.5 | element 5 |
| 11 | 35.159 | 3.2 | air |  |
| 12 | -51.546 | 1.1 | 1.744 / 45 | element 6 |
| 13 | 29 | 4.7 | 1.80384 / 33.9 | element 7 |
| 14 | -99.982 | 41.25 | air |  |
| 15 | 59.846 | 2.7 | 1.49782 / 82.5 | element 8 |
| 16 | -30.5 | 1 | 1.80518 / 25.3 | element 9 |
| 17 | -44.528 | 0.2 | air |  |
| 18 | 30.3053 | 2.7 | 1.49782 / 82.5 | element 10 |
| 19 | 216.503 | 1.129 | air |  |
| 20 | 114.358 | 2.4 | 1.80518 / 25.3 | element 11 |
| 21 | -18 | 1 | 1.6516 / 58.5 | element 12 |
| 22 | 25.297 | 3.1 | air |  |
| 23 | -14.32 | 1 | 1.59319 / 67.9 | element 13 |
| 24 | -367.727 | 11.595 | air |  |
| 25 | -42.161 | 2 | 1.79668 / 45.4 | element 14 |
| 26 | -30.296 | 0.2 | air |  |
| 27 | -81.96 | 1.2 | 1.80518 / 25.3 | element 15 |
| 28 | 29.747 | 5.8 | 1.49782 / 82.5 | element 16 |
| 29 | -33.739 | 0.2 | air |  |
| 30 | 76.558 | 3.8 | 1.49782 / 82.5 | element 17 |
| 31 | -54.623 | 0.2 | air |  |
| 32 | 40.327 | 5.2 | 1.49782 / 82.5 | element 18 |
| 33 | -51.417 | 39.423702 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.9 | mm | 0.0596 | printed | lens table of Table 17 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39.72 | mm | 0.159 | printed | lens table of Table 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 39.4237). The
  patent means something else, or the number was misread.
- The space after surface 7, 14, 19, 24 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
