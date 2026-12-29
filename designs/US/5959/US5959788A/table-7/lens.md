# Camera lens, 6 elements, 100 mm, f/6.3

- lens: US5959788A/table-7
- source: US5959788A
- example: Table 7, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 6.3
- half_field_deg: 17.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Image readout lens with small
chromatic aberration and image readout apparatus". It has 6 elements with spherical surfaces only.
The focal length is 100 mm at f/6.3, with a half field of 17.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.451 | 3.63 | 1.7725 / 49.6 | element 1 |
| 2 | 52.838 | 0.15 | air |  |
| 3 | 20.715 | 4.15 | 1.497 / 81.6 | element 2 |
| 4 | 42.794 | 0 | air |  |
| 5 | 42.794 | 1.83 | 1.59551 / 39.2 | element 3 |
| 6 | 15.044 | 23.66 | air |  |
| 7 | -25.833 | 1.6 | 1.56732 / 42.8 | element 4 |
| 8 | 948.84 | 0 | air |  |
| 9 | 948.84 | 3.07 | 1.497 / 81.6 | element 5 |
| 10 | -64.177 | 0.15 | air |  |
| 11 | -132.829 | 4.39 | 1.7725 / 49.6 | element 6 |
| 12 | -31.898 | 69.346725 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.211 | mm | 0.05 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 69.3467). The
  patent means something else, or the number was misread.
