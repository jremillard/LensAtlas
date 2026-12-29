# Camera lens, 9 elements, 100 mm, f/2

- lens: US4566764A/example-2
- source: US4566764A
- example: Example 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 42.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle lens". It has 9
elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field of 42.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 345.741 | 13.165 | 1.60311 / 60.7 | element 1 |
| 2 | 1817.143 | 0.816 | air |  |
| 3 | 144.478 | 6.531 | 1.64769 / 33.8 | element 2 |
| 4 | 57.009 | 26.353 | air |  |
| 5 | 323.662 | 11.226 | 1.48749 / 70.1 | element 3 |
| 6 | 67.288 | 34.175 | air |  |
| 7 | 144.572 | 14.287 | 1.80518 / 25.4 | element 4 |
| 8 | -2624.306 | 18.524 | air |  |
| 9 | 393.758 | 38.906 | 1.8061 / 40.9 | element 5 |
| 10 | -119.088 | 0.816 | air |  |
| 11 | -201.635 | 31.35 | 1.48749 / 70.1 | element 6 |
| 12 | -66.128 | 6.123 | 1.80518 / 25.4 | element 7 |
| 13 | 174.399 | 8.021 | air |  |
| 14 | -343.982 | 12.413 | 1.691 / 54.8 | element 8 |
| 15 | -100.274 | 0.816 | air |  |
| 16 | 711.868 | 13.879 | 1.691 / 54.8 | element 9 |
| 17 | -152.136 | 148.989421 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.49 | mm | 0.05 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 148.989). The
  patent means something else, or the number was misread.
