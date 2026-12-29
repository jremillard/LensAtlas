# Camera lens, 6 elements, 100 mm, f/3.5

- lens: US5959788A/table-3
- source: US5959788A
- example: Table 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 17.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Image readout lens with small
chromatic aberration and image readout apparatus". It has 6 elements with spherical surfaces only.
The focal length is 100 mm at f/3.5, with a half field of 17.3 degrees.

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
| 1 | 67.486 | 5.75 | 1.7725 / 49.6 | element 1 |
| 2 | 200.941 | 0.38 | air |  |
| 3 | 28.042 | 10.4 | 1.5924 / 68.3 | element 2 |
| 4 | 49.85 | 0 | air |  |
| 5 | 49.85 | 2.29 | 1.71735 / 29.5 | element 3 |
| 6 | 23.518 | 31.77 | air |  |
| 7 | -19.349 | 2.31 | 1.62005 / 36.3 | element 4 |
| 8 | -56.824 | 0 | air |  |
| 9 | -56.824 | 7.36 | 1.7725 / 49.6 | element 5 |
| 10 | -27.861 | 1.83 | air |  |
| 11 | infinity | 6.9 | 1.5924 / 68.3 | element 6 |
| 12 | -67.341 | 51.842383 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.137 | mm | 0.05 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 51.8424). The
  patent means something else, or the number was misread.
