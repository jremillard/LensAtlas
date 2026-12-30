# Camera lens, 6 elements, 16.23 mm

- lens: US8223245B2/example-4
- source: US8223245B2
- example: Example 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.23
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and image pickup apparatus". It
has 6 elements with spherical surfaces only. The focal length is 16.23 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.319 | 2.49 | 1.62588 / 35.7 | element 1 |
| 2 | 13.063 | 3.35 | air |  |
| 3 | 16.745 | 4.5 | 1.83481 / 42.7 | element 2 |
| 4 | -53.904 | 0.2 | air |  |
| 5 | 8.82 | 4.48 | 1.83481 / 42.7 | element 3 |
| 6 | 17.819 | 0.8 | air |  |
| 7 | 51.089 | 1.5 | 1.92286 / 18.9 | element 4 |
| 8 | 5.596 | 1.14 | air |  |
| 9 | infinity | 0.2 | air | stop |
| 10 | 10.779 | 1.59 | 1.92286 / 18.9 | element 5 |
| 11 | 8.427 | 1.95 | air |  |
| 12 | 12.578 | 2.38 | 1.83481 / 42.7 | element 6 |
| 13 | -18.168 | 6.290978 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.23 | mm | 0.0649 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 6.34 | mm | 0.0254 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 6.29098). The
  patent means something else, or the number was misread.
