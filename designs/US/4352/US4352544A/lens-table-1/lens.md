# Camera lens, 6 elements, 1 mm

- lens: US4352544A/lens-table-1
- source: US4352544A
- example: Lens table 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle photographic camera lens
system". It has 6 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.669 | 0.094 | 1.72 / 43.7 | element 1 |
| 2 | 9.738 | 0.003 | air |  |
| 3 | 1.281 | 0.063 | 1.62041 / 60.27 | element 2 |
| 4 | 0.387 | 0.538 | air |  |
| 5 | 0.875 | 0.3 | 1.8044 / 39.62 | element 3 |
| 6 | -1.243 | 0.091 | air |  |
| 7 | -0.853 | 0.042 | 1.78472 / 25.71 | element 4 |
| 8 | 0.996 | 0.052 | air |  |
| 9 | -1.558 | 0.074 | 1.62041 / 60.27 | element 5 |
| 10 | -0.588 | 0.003 | air |  |
| 11 | 10.557 | 0.091 | 1.61272 / 58.75 | element 6 |
| 12 | -0.994 | 1.310761 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Lens table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.88 | mm | 0.006 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.31076). The
  patent means something else, or the number was misread.
