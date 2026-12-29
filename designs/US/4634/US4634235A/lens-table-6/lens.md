# Camera lens, 8 elements, 31 mm, f/5.6

- lens: US4634235A/lens-table-6
- source: US4634235A
- example: Lens table 6, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 31
- f_number: 5.6
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Lens system capable of converting focal length
by addition of a lens". It has 8 elements with spherical surfaces only. The focal length is 31 mm at
f/5.6, with a half field of 24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.233 | 4.84 | 1.744 / 44.87 | element 1 |
| 2 | 35.154 | 1.1 | air |  |
| 3 | -92.231 | 1.42 | 1.7618 / 26.91 | element 2 |
| 4 | 12.86 | 1.87 | air |  |
| 5 | 32.293 | 3.07 | 1.834 / 37.34 | element 3 |
| 6 | -14.405 | 1.49 | 1.72342 / 37.99 | element 4 |
| 7 | -70.229 | 0.5 | air |  |
| 8 | 42.287 | 1.3 | 1.8061 / 40.74 | element 5 |
| 9 | -76.972 | 0.5 | air |  |
| 10 | -17.164 | 0.9 | 1.5934 / 34.82 | element 6 |
| 11 | 62.261 | 0.3 | air |  |
| 12 | 3999.342 | 2 | 1.7725 / 49.62 | element 7 |
| 13 | -18.493 | 0.1 | air |  |
| 14 | 40.652 | 1 | 1.5934 / 34.82 | element 8 |
| 15 | 21.31 | 20.504408 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31 | mm | 0.124 | printed | lens table of Lens table 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.9 | mm | 0.152 | printed | lens table of Lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 20.5044). The
  patent means something else, or the number was misread.
