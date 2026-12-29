# Camera lens, 5 elements, 52.02 mm, f/1.83

- lens: US6233101B1/example-1
- source: US6233101B1
- example: Example 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 52.02
- f_number: 1.83
- half_field_deg: 6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Modified gaussian lens". It has 5
elements with spherical surfaces only. The focal length is 52.02 mm at f/1.83, with a half field of
6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.243 | 6.77 | 1.62041 / 60.3 | element 1 |
| 2 | 177.354 | 0.11 | air |  |
| 3 | 16.011 | 5.06 | 1.62041 / 60.3 | element 2 |
| 4 | 37.176 | 2.68 | air |  |
| 5 | 146.029 | 4.01 | 1.80517 / 25.4 | element 3 |
| 6 | 8.375 | 4 | air |  |
| 7 | infinity | 3.57 | air | stop |
| 8 | -11.356 | 1.42 | 1.51823 / 58.9 | element 4 |
| 9 | -19.516 | 1.2 | air |  |
| 10 | 39.008 | 7.62 | 1.70153 / 41.2 | element 5 |
| 11 | -23.134 | 17.619785 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 52.02 | mm | 0.208 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 15.01 | mm | 0.06 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 17.6198). The
  patent means something else, or the number was misread.
