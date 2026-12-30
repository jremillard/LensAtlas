# Camera lens, 10 elements, 55.7 mm, f/1.44

- lens: US8873159B2/lens-table-3
- source: US8873159B2
- example: Lens table 3, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 55.7
- f_number: 1.44
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Telephoto lens system". It has 10
elements with spherical surfaces only. The focal length is 55.7 mm at f/1.44.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 197.353 | 5.47 | 1.8042 / 46.5 | element 1 |
| 2 | -131.514 | 0.1 | air |  |
| 3 | 38.642 | 5.13 | 1.6968 / 55.5 | element 2 |
| 4 | 101.515 | 3.76 | air |  |
| 5 | -84.219 | 1.7 | 1.76182 / 26.6 | element 3 |
| 6 | 25.468 | 0.11 | air |  |
| 7 | 25.805 | 8.73 | 1.85135 / 40.1 | element 4 |
| 8 | -102.73 | 2 | air |  |
| 9 | 185.666 | 4.99 | 1.84666 / 23.8 | element 5 |
| 10 | -30.289 | 1.2 | 1.83481 / 42.7 | element 6 |
| 11 | 27.223 | 11.246 | air |  |
| 12 | infinity | 3.44 | air | stop |
| 13 | -25.977 | 4 | 1.72825 / 28.3 | element 7 |
| 14 | 26.385 | 5.48 | 1.883 / 40.8 | element 8 |
| 15 | -34.444 | 1.95 | air |  |
| 16 | 45.552 | 4.72 | 1.83481 / 42.7 | element 9 |
| 17 | -53.119 | 1.13 | air |  |
| 18 | -32.934 | 1.4 | 1.6398 / 34.6 | element 10 |
| 19 | -71583.423 | 19.18 | air |  |
| 20 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | -0.004106 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 55.7 | mm | 0.223 | printed | lens table of Lens table 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | lens table of Lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated -0.00410582).
  The patent means something else, or the number was misread.
- The space after surface 8, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
