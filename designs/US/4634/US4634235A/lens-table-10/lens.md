# Camera lens, 7 elements, 35 mm, f/6.7

- lens: US4634235A/lens-table-10
- source: US4634235A
- example: Lens table 10, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 6.7
- half_field_deg: 17.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Lens system capable of converting focal length
by addition of a lens". It has 7 elements with spherical surfaces only. The focal length is 35 mm at
f/6.7, with a half field of 17.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.699 | 7 | 1.7725 / 49.62 | element 1 |
| 2 | 42.908 | 1.4 | air |  |
| 3 | -144.309 | 2.49 | 1.72825 / 28.32 | element 2 |
| 4 | 18.009 | 3.14 | air |  |
| 5 | 47.519 | 3.09 | 1.834 / 37.34 | element 3 |
| 6 | -71.59 | 0.5 | air |  |
| 7 | 23.917 | 1.3 | 1.8042 / 46.5 | element 4 |
| 8 | 173.586 | 0.9 | air |  |
| 9 | -16.585 | 0.9 | 1.5934 / 34.82 | element 5 |
| 10 | 36.208 | 0.6 | air |  |
| 11 | -148.507 | 2.2 | 1.7725 / 49.62 | element 6 |
| 12 | -15.116 | 0.1 | air |  |
| 13 | 27.044 | 1 | 1.5934 / 34.82 | element 7 |
| 14 | 20.575 | 23.89701 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | lens table of Lens table 10 in text.md |
| bf | paraxial focus from the last surface of the table |  | 55.1 | mm | 0.22 | printed | lens table of Lens table 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 23.897). The
  patent means something else, or the number was misread.
