# Camera lens, 6 elements, 100 mm, f/8

- lens: US5959788A/table-13
- source: US5959788A
- example: Table 13, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 8
- half_field_deg: 23.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Image readout lens with small
chromatic aberration and image readout apparatus". It has 6 elements with spherical surfaces only.
The focal length is 100 mm at f/8, with a half field of 23.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.042 | 4.05 | 1.7725 / 49.6 | element 1 |
| 2 | 59.749 | 0.2 | air |  |
| 3 | 21.52 | 4.58 | 1.497 / 81.6 | element 2 |
| 4 | 35.847 | 0 | air |  |
| 5 | 35.847 | 1.87 | 1.62005 / 36.3 | element 3 |
| 6 | 16.115 | 20.74 | air |  |
| 7 | -27.919 | 1.75 | 1.56732 / 42.8 | element 4 |
| 8 | 413.357 | 0 | air |  |
| 9 | 413.357 | 3.15 | 1.497 / 81.6 | element 5 |
| 10 | -79.592 | 0.19 | air |  |
| 11 | -212.312 | 4.84 | 1.7725 / 49.6 | element 6 |
| 12 | -34.368 | 71.91377 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 13 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.346 | mm | 0.05 | printed | lens table of Table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 71.9138). The
  patent means something else, or the number was misread.
